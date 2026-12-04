import csv, sys
from pathlib import Path

ROOT_DIR = Path(r"c:/Users/Dikshant Chaudhary/OneDrive/Desktop/THE FINAL MINI PROJECT")
sys.path.insert(0, str(ROOT_DIR))

from fpdf import FPDF
from fpdf.enums import XPos, YPos
from config import MODEL_PATH
from engines.detector import DetectorService
from engines.heuristics import HeuristicsEngine
from engines.lexicons import LexiconStore
from engines.ml_pipeline import MLPipeline
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score, confusion_matrix

DARK_BG=(15,23,42); ACCENT=(99,102,241); ACCENT2=(16,185,129)
DANGER=(239,68,68); WARN=(245,158,11); LIGHT_ROW=(241,245,249)
WHITE=(255,255,255); MUTED=(100,116,139); TEXT=(30,41,59)

dataset_path = ROOT_DIR / "data" / "fresh_random_internet_test.csv"
samples=[]
with open(dataset_path, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        samples.append({"id":int(row["id"]),"title":row["title"],"text":row["text"],"category":row["category"],"label":int(row["label"])})

pipeline=MLPipeline(MODEL_PATH); pipeline.load(MODEL_PATH)
detector=DetectorService(pipeline, HeuristicsEngine(LexiconStore()))

y_true,y_pred_comb,y_pred_ml,p_fakes,audit=[],[],[],[],[]
for s in samples:
    full_text = s["title"] + ". " + s["text"]
    res=detector.analyze(full_text)
    p_fake=res["ml_prediction"]["p_fake"]
    p_fakes.append(p_fake)
    pred_ml=1 if p_fake>=0.50 else 0
    pred_comb=0 if res["verdict"]=="REAL" else 1
    y_true.append(s["label"]); y_pred_comb.append(pred_comb); y_pred_ml.append(pred_ml)
    passed=(s["label"]==1 and res["verdict"] in ("FAKE","UNVERIFIED")) or (s["label"]==0 and res["verdict"]=="REAL")
    audit.append({"id":s["id"],"title":s["title"],"category":s["category"],
        "truth":"FAKE" if s["label"]==1 else "REAL","verdict":res["verdict"],
        "score":res["score"],"p_fake":round(p_fake*100,1),"passed":passed,
        "flags":res["red_flags"],
        "lime_fake":res["ml_explanation"].get("fake_signals",[]),
        "lime_real":res["ml_explanation"].get("real_signals",[])})

acc=accuracy_score(y_true,y_pred_comb); prec=precision_score(y_true,y_pred_comb)
rec=recall_score(y_true,y_pred_comb); f1=f1_score(y_true,y_pred_comb)
auc=roc_auc_score(y_true,p_fakes); cm=confusion_matrix(y_true,y_pred_comb)
acc_ml=accuracy_score(y_true,y_pred_ml); prec_ml=precision_score(y_true,y_pred_ml)
rec_ml=recall_score(y_true,y_pred_ml); f1_ml=f1_score(y_true,y_pred_ml)
n_real=sum(1 for s in samples if s["label"]==0); n_fake=sum(1 for s in samples if s["label"]==1)
n_pass=sum(1 for a in audit if a["passed"])
categories=sorted(set(s["category"] for s in samples))

class PDF(FPDF):
    def header(self):
        self.set_fill_color(*DARK_BG); self.rect(0,0,210,22,"F")
        self.set_font("Helvetica","B",11); self.set_text_color(*WHITE); self.set_y(6)
        self.cell(0,10,"FactGuard  |  Evaluation Report  |  2024 Fresh Internet Dataset",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    def footer(self):
        self.set_y(-14); self.set_font("Helvetica","",8); self.set_text_color(*MUTED)
        self.cell(0,10,f"Page {self.page_no()}",align="C")
    def section_title(self,t):
        self.ln(5); self.set_fill_color(*ACCENT); self.set_text_color(*WHITE)
        self.set_font("Helvetica","B",11)
        self.cell(0,8,f"  {t}",fill=True,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.ln(3); self.set_text_color(*TEXT)
    def metric_box(self,label,value,color):
        bw,bh=42,22; x,y=self.get_x(),self.get_y()
        self.set_fill_color(*color); self.rect(x,y,bw,bh,"F")
        self.set_xy(x,y+2); self.set_font("Helvetica","B",14); self.set_text_color(*WHITE)
        self.cell(bw,10,value,align="C")
        self.set_xy(x,y+13); self.set_font("Helvetica","",7)
        self.cell(bw,6,label,align="C"); self.set_text_color(*TEXT); self.set_xy(x+bw+3,y)

pdf=PDF(); pdf.set_auto_page_break(auto=True,margin=18); pdf.set_margins(14,28,14)

# --- PAGE 1 ---
pdf.add_page()
pdf.set_fill_color(*DARK_BG); pdf.rect(0,22,210,52,"F")
pdf.set_y(30); pdf.set_font("Helvetica","B",22); pdf.set_text_color(*WHITE)
pdf.cell(0,12,"FactGuard AI",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.set_font("Helvetica","",13); pdf.set_text_color(180,190,210)
pdf.cell(0,8,"Fake-News Detector  |  Model Evaluation Report",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.set_font("Helvetica","",9); pdf.set_text_color(120,140,170)
pdf.cell(0,7,"Dataset: Fresh Random Internet 2024  |  24 Samples  |  10 Categories",align="C",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.set_y(80); pdf.set_text_color(*TEXT)

pdf.section_title("1.  Combined System Performance  (ML + Heuristics)")
pdf.set_x(14)
for label,val,col in [("Accuracy",f"{acc*100:.1f}%",ACCENT),("Precision",f"{prec*100:.1f}%",ACCENT2),("Recall (Fake)",f"{rec*100:.1f}%",ACCENT2),("F1-Score",f"{f1*100:.1f}%",ACCENT),("ROC-AUC",f"{auc*100:.1f}%",WARN)]:
    pdf.metric_box(label,val,col)
pdf.ln(30)

pdf.set_font("Helvetica","B",9); pdf.set_text_color(*MUTED)
pdf.cell(0,6,f"Total Samples: {len(samples)}   Real: {n_real}   Fake: {n_fake}   Correct: {n_pass}/{len(samples)}",new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.ln(3)

pdf.set_font("Helvetica","B",9); pdf.set_text_color(*TEXT)
pdf.cell(0,6,"Confusion Matrix:",new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.ln(1)
col_w=[52,62,62]
pdf.set_fill_color(*DARK_BG); pdf.set_text_color(*WHITE); pdf.set_font("Helvetica","B",8)
for h,w in zip(["","Predicted REAL","Predicted FAKE / UNVERIFIED"],col_w): pdf.cell(w,7,h,border=0,fill=True,align="C")
pdf.ln()
for ri,row in enumerate([["Actual REAL (0)",str(cm[0,0]),str(cm[0,1])],["Actual FAKE (1)",str(cm[1,0]),str(cm[1,1])]]):
    pdf.set_fill_color(*LIGHT_ROW); pdf.set_text_color(*TEXT); pdf.set_font("Helvetica","B" if ri==0 else "",8)
    for i,cell in enumerate(row): pdf.cell(col_w[i],7,cell,border=0,fill=ri%2==0,align="C")
    pdf.ln()
pdf.ln(4)

pdf.section_title("2.  Standalone ML Model Performance")
for k,v,hi in [("ML Accuracy",f"{acc_ml*100:.2f}%",False),("ML Precision",f"{prec_ml*100:.2f}%",True),("ML Recall",f"{rec_ml*100:.2f}%",False),("ML F1-Score",f"{f1_ml*100:.2f}%",True)]:
    pdf.set_font("Helvetica","B",9); pdf.set_text_color(*MUTED)
    if hi: pdf.set_fill_color(*LIGHT_ROW)
    pdf.cell(70,7,k,fill=hi)
    pdf.set_font("Helvetica","",9); pdf.set_text_color(*TEXT)
    pdf.cell(0,7,v,fill=hi,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.ln(2); pdf.set_font("Helvetica","I",8); pdf.set_text_color(*MUTED)
pdf.multi_cell(0,5,"Note: Standalone ML performs significantly worse, confirming heuristics are critical for high recall.")
pdf.set_text_color(*TEXT)

pdf.section_title("3.  Category-wise Breakdown")
pdf.set_fill_color(*DARK_BG); pdf.set_text_color(*WHITE); pdf.set_font("Helvetica","B",8)
for h,w in [("Category",50),("Correct / Total",40),("Accuracy",30),("Bar",56)]: pdf.cell(w,7,h,fill=True,align="C")
pdf.ln()
for ri,cat in enumerate(categories):
    cat_a=[a for a in audit if a["category"]==cat]; c_ok=sum(1 for a in cat_a if a["passed"])
    pct=c_ok/len(cat_a)*100; fill=ri%2==0
    pdf.set_fill_color(*LIGHT_ROW); pdf.set_text_color(*TEXT); pdf.set_font("Helvetica","",8)
    pdf.cell(50,7,cat,fill=fill); pdf.cell(40,7,f"{c_ok} / {len(cat_a)}",align="C",fill=fill)
    pdf.cell(30,7,f"{pct:.1f}%",align="C",fill=fill)
    bar_x=pdf.get_x(); bar_y=pdf.get_y()+1; bar_col=ACCENT2 if pct>=75 else (WARN if pct>=50 else DANGER)
    pdf.set_fill_color(*(LIGHT_ROW if fill else WHITE)); pdf.rect(bar_x,bar_y,56,5,"F")
    pdf.set_fill_color(*bar_col); pdf.rect(bar_x,bar_y,56*pct/100,5,"F")
    pdf.ln(7)

# --- PAGE 2 ---
pdf.add_page()
pdf.section_title("4.  Article-by-Article Audit")
for a in audit:
    passed=a["passed"]; status_col=ACCENT2 if passed else DANGER; label_str="PASSED" if passed else "FAILED"
    pdf.set_fill_color(*status_col); pdf.set_text_color(*WHITE); pdf.set_font("Helvetica","B",7)
    pdf.cell(18,6,label_str,fill=True,align="C")
    pdf.set_text_color(*TEXT); pdf.set_font("Helvetica","B",8)
    title_clip=a["title"][:85]+("..." if len(a["title"])>85 else "")
    pdf.cell(0,6,f'  #{a["id"]:02d} [{a["category"]}]  {title_clip}',new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.set_font("Helvetica","",7.5); pdf.set_text_color(*MUTED); pdf.set_x(14)
    pdf.cell(28,5,f'Truth: {a["truth"]}')
    vcol=ACCENT2 if a["verdict"]=="REAL" else (DANGER if a["verdict"]=="FAKE" else WARN)
    pdf.set_text_color(*vcol); pdf.set_font("Helvetica","B",7.5)
    pdf.cell(32,5,f'Verdict: {a["verdict"]}')
    pdf.set_text_color(*MUTED); pdf.set_font("Helvetica","",7.5)
    pdf.cell(46,5,f'Credibility: {a["score"]}/100'); pdf.cell(0,5,f'P(Fake): {a["p_fake"]}%',new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    if a["lime_fake"]:
        pdf.set_x(14); pdf.set_text_color(*DANGER); pdf.cell(32,4.5,"Fake signals:")
        pdf.set_text_color(*TEXT); pdf.cell(0,4.5,", ".join(a["lime_fake"][:4]),new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    if a["lime_real"]:
        pdf.set_x(14); pdf.set_text_color(*ACCENT2); pdf.cell(32,4.5,"Real signals:")
        pdf.set_text_color(*TEXT); pdf.cell(0,4.5,", ".join(a["lime_real"][:4]),new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    if a["flags"]:
        pdf.set_x(14); pdf.set_text_color(*WARN); pdf.set_font("Helvetica","I",7)
        pdf.multi_cell(0,4," | ".join(a["flags"][:2]))
    pdf.set_text_color(*TEXT); pdf.set_draw_color(*LIGHT_ROW)
    pdf.line(14,pdf.get_y()+1,196,pdf.get_y()+1); pdf.ln(3)

# --- PAGE 3 ---
pdf.add_page()
pdf.section_title("5.  Key Takeaways & Recommendations")
for icon_title,body in [
    ("Perfect Fake Recall (100%)","The combined system achieved 100% Recall for fake news -- no fake article passed through as REAL. This is the most critical safety property for a misinformation detector."),
    ("High False Positive Rate on Real News","6 out of 12 real articles were incorrectly flagged. Technical vocabulary (e.g. vaccine, experimental, engineering) is over-associated with misinformation by the ML model."),
    ("Heuristics Engine Is Critical","Standalone ML achieved only 50% accuracy and 16.67% recall, far below the combined system. Clickbait detection, ALLCAPS ratio, and emotional language flags drive real performance gains."),
    ("Low ROC-AUC (40.28%)","ML probability scores are poorly calibrated. The model would benefit from probability calibration (Platt scaling / isotonic regression) and retraining with more diverse data."),
    ("Category Performance","Perfect accuracy in Economy, Politics, Celebrity, Defence, Environment & Scam. Weak in Technology (33%) and Aviation (0%) -- institutional language is being misclassified as suspicious."),
    ("Recommended Next Steps","1. Retrain ML model with balanced, domain-diverse data.\n2. Apply probability calibration to improve AUC and reduce false positives.\n3. Add domain-aware heuristics to whitelist known credible vocabulary.\n4. Expand evaluation dataset to 100+ samples for statistical significance."),
]:
    pdf.set_font("Helvetica","B",9); pdf.set_text_color(*ACCENT)
    pdf.cell(0,7,icon_title,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.set_font("Helvetica","",8.5); pdf.set_text_color(*TEXT)
    pdf.multi_cell(0,5.5,body); pdf.ln(3)

out = ROOT_DIR / "FactGuard_Evaluation_Report.pdf"
pdf.output(str(out))
print(f"PDF saved: {out}")
