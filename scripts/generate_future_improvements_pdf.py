"""Generate a styled Future Improvements PDF report for FactGuard."""

from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from datetime import date

ROOT_DIR = Path(r"c:/Users/Dikshant Chaudhary/OneDrive/Desktop/THE FINAL MINI PROJECT")

# --- Palette ---
DARK_BG    = (15, 23, 42)
ACCENT     = (99, 102, 241)
ACCENT2    = (16, 185, 129)
DANGER     = (239, 68, 68)
WARN       = (245, 158, 11)
PURPLE     = (139, 92, 246)
CYAN       = (6, 182, 212)
LIGHT_ROW  = (241, 245, 249)
WHITE      = (255, 255, 255)
MUTED      = (100, 116, 139)
TEXT       = (30, 41, 59)
CARD_BG    = (248, 250, 252)


class PDF(FPDF):
    def header(self):
        self.set_fill_color(*DARK_BG)
        self.rect(0, 0, 210, 22, "F")
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*WHITE)
        self.set_y(6)
        self.cell(0, 10, "FactGuard AI  |  Future Improvements Roadmap", align="C",
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def footer(self):
        self.set_y(-14)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*MUTED)
        self.cell(0, 10, f"Page {self.page_no()}  |  FactGuard Improvement Plan  |  {date.today().strftime('%B %Y')}", align="C")

    def section_title(self, number, title, color=None):
        color = color or ACCENT
        self.ln(6)
        self.set_fill_color(*color)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 9, f"  {number}  {title}", fill=True,
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)
        self.set_text_color(*TEXT)

    def priority_badge(self, label, color):
        x, y = self.get_x(), self.get_y()
        self.set_fill_color(*color)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 7)
        self.cell(22, 5, label, fill=True, align="C")
        self.set_text_color(*TEXT)

    def improvement_card(self, number, title, problem, solution, impact, effort, priority_label, priority_color):
        # Card background
        x, y = self.get_x(), self.get_y()
        card_h = 38
        self.set_fill_color(*CARD_BG)
        self.rect(14, y, 182, card_h, "F")
        self.set_draw_color(*LIGHT_ROW)
        self.rect(14, y, 182, card_h, "D")

        # Left accent bar
        self.set_fill_color(*priority_color)
        self.rect(14, y, 3, card_h, "F")

        # Title row
        self.set_xy(19, y + 2)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*priority_color)
        self.cell(6, 5, f"{number}.")
        self.set_text_color(*TEXT)
        self.cell(120, 5, title)
        # Priority badge
        self.set_fill_color(*priority_color)
        self.set_text_color(*WHITE)
        self.set_font("Helvetica", "B", 7)
        self.cell(28, 5, priority_label, fill=True, align="C",
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Problem
        self.set_x(19)
        self.set_font("Helvetica", "B", 7.5)
        self.set_text_color(*MUTED)
        self.cell(20, 4.5, "Problem:")
        self.set_font("Helvetica", "", 7.5)
        self.set_text_color(*TEXT)
        self.cell(0, 4.5, problem[:105] + ("..." if len(problem) > 105 else ""),
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Solution
        self.set_x(19)
        self.set_font("Helvetica", "B", 7.5)
        self.set_text_color(*MUTED)
        self.cell(20, 4.5, "Solution:")
        self.set_font("Helvetica", "", 7.5)
        self.set_text_color(*TEXT)
        self.cell(0, 4.5, solution[:105] + ("..." if len(solution) > 105 else ""),
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Impact + Effort inline
        self.set_x(19)
        self.set_font("Helvetica", "B", 7.5)
        self.set_text_color(*MUTED)
        self.cell(20, 4.5, "Impact:")
        self.set_font("Helvetica", "I", 7.5)
        self.set_text_color(*ACCENT2)
        self.cell(80, 4.5, impact)
        self.set_font("Helvetica", "B", 7.5)
        self.set_text_color(*MUTED)
        self.cell(20, 4.5, "Effort:")
        self.set_font("Helvetica", "I", 7.5)
        self.set_text_color(*WARN)
        self.cell(0, 4.5, effort, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        self.ln(card_h - (self.get_y() - y) + 3)


improvements = [
    # (number, title, problem, solution, impact, effort, priority_label, priority_color)
    (1, "Transformer-Based Deep Learning Model (BERT / RoBERTa)",
     "Current TF-IDF + Logistic Regression has only 50% standalone accuracy and weak AUC (40%).",
     "Replace or augment with a fine-tuned RoBERTa / DistilBERT model for semantic understanding.",
     "Major boost in accuracy, AUC and false-positive reduction on technical articles.",
     "High -- requires GPU, fine-tuning pipeline, and labelled data.",
     "CRITICAL", DANGER),

    (2, "Probability Calibration (Platt Scaling / Isotonic Regression)",
     "ML outputs are poorly calibrated -- P(Fake) scores do not reliably reflect true probabilities.",
     "Apply sklearn CalibratedClassifierCV with isotonic regression after training.",
     "Reduces false positives; improves ROC-AUC and threshold-based verdict reliability.",
     "Low -- a few lines of sklearn code post-training.",
     "HIGH", WARN),

    (3, "Larger & More Diverse Training Dataset",
     "Model trained mainly on ISOT + WELFake (English news circa 2015-2018). Lacks recent and multilingual data.",
     "Add LIAR, FakeNewsNet, MultiFC datasets; include 2023-2024 articles and non-English sources.",
     "Better generalization across domains, time periods, and languages.",
     "Medium -- data sourcing, cleaning, re-training pipeline.",
     "HIGH", WARN),

    (4, "Domain-Aware Heuristics Whitelist",
     "Legitimate technical/medical vocabulary (vaccine, experimental, collision) triggers false positives.",
     "Build a domain vocabulary whitelist (Medical, Science, Aviation, Tech) to suppress spurious flags.",
     "Cuts false positive rate on real technical news significantly (Aviation 0% -> ~80% target).",
     "Low -- curated keyword lists + heuristic config update.",
     "HIGH", WARN),

    (5, "Real-Time URL & Source Verification",
     "Currently no URL credibility check; the system only looks at text content.",
     "Integrate MediaBias/FactCheck API or NewsGuard scores to verify the source domain credibility.",
     "Catches fake news from known disreputable domains regardless of text style.",
     "Medium -- requires API key, async HTTP requests, caching layer.",
     "MEDIUM", ACCENT),

    (6, "Multi-Modal Analysis (Image & Metadata)",
     "System only processes headline text; ignores images, publish dates, and social metadata.",
     "Add image forensic detection (ELA analysis) and metadata checks (author, date, site WHOIS).",
     "Detects manipulated images and suspicious publisher metadata -- major coverage expansion.",
     "High -- separate computer vision pipeline and metadata API integrations.",
     "MEDIUM", ACCENT),

    (7, "Active Learning & Continuous Model Retraining",
     "Model is static -- it never learns from user feedback or new misinformation trends.",
     "Log user corrections/feedback to a retraining queue; automate periodic fine-tuning cycles.",
     "Model improves over time and adapts to emerging fake news patterns.",
     "Medium -- feedback pipeline, scheduler, CI/CD for model versioning.",
     "MEDIUM", ACCENT),

    (8, "Multilingual Support",
     "System only works on English text; India-specific and regional language news is not covered.",
     "Integrate multilingual models (XLM-RoBERTa) and add language detection pre-processing.",
     "Unlocks Hindi, Tamil, Bengali, etc. -- critical for Indian misinformation landscape.",
     "High -- multilingual training data, model selection, UI language toggle.",
     "MEDIUM", ACCENT),

    (9, "Claim-Level Fact-Checking Integration",
     "Verdict is applied to the entire article; individual claims within the article are not checked.",
     "Integrate with ClaimBuster API or Google Fact Check Tools API for per-claim verification.",
     "Pinpoint exactly which sentence/claim is false instead of a blanket article verdict.",
     "Medium -- API integration, claim extraction NLP pipeline.",
     "MEDIUM", ACCENT),

    (10, "Enhanced Explainability (SHAP + Attention Maps)",
     "Current LIME explanations are unstable (random sampling) and limited to word-level features.",
     "Replace/augment LIME with SHAP values and, for transformer models, add attention visualizations.",
     "More reliable, consistent explanations; builds user trust and aids debugging.",
     "Medium -- SHAP library integration, front-end visualization component.",
     "LOW", CYAN),

    (11, "REST API & Browser Extension",
     "Currently accessible only via the web app; no programmatic access or inline browser checking.",
     "Publish a documented REST API (OpenAPI/Swagger) and build a Chrome/Firefox extension.",
     "Allows third-party integrations and lets users fact-check news inline while browsing.",
     "Medium -- API versioning, extension development, rate limiting.",
     "LOW", CYAN),

    (12, "Production Deployment & Scalability",
     "Flask dev server is not production-ready; no load balancing, caching, or async workers.",
     "Deploy with Gunicorn + Nginx; add Redis caching, Celery task queue, Docker containerization.",
     "Handles concurrent users; reduces response latency; enables cloud deployment.",
     "Medium-High -- DevOps work, cloud infra (AWS/GCP/Azure).",
     "LOW", CYAN),
]

# Priority summary counts
n_critical = sum(1 for i in improvements if i[6] == "CRITICAL")
n_high     = sum(1 for i in improvements if i[6] == "HIGH")
n_medium   = sum(1 for i in improvements if i[6] == "MEDIUM")
n_low      = sum(1 for i in improvements if i[6] == "LOW")

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=18)
pdf.set_margins(14, 28, 14)

# ─── PAGE 1 -- Cover + Executive Summary ─────────────────────────────────────
pdf.add_page()

# Hero
pdf.set_fill_color(*DARK_BG)
pdf.rect(0, 22, 210, 60, "F")
pdf.set_y(30)
pdf.set_font("Helvetica", "B", 24)
pdf.set_text_color(*WHITE)
pdf.cell(0, 13, "FactGuard AI", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "", 14)
pdf.set_text_color(180, 190, 210)
pdf.cell(0, 8, "Future Improvements Roadmap", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("Helvetica", "", 9)
pdf.set_text_color(120, 140, 170)
pdf.cell(0, 7, f"Based on system evaluation results  |  {date.today().strftime('%d %B %Y')}",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(4)
pdf.set_font("Helvetica", "I", 8)
pdf.set_text_color(100, 120, 160)
pdf.cell(0, 6, "12 Identified Improvements  |  4 Priority Tiers  |  Technical & Strategic Scope",
         align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.set_y(90)
pdf.set_text_color(*TEXT)

# ── Executive Summary ──
pdf.section_title("", "Executive Summary", DARK_BG)
pdf.set_font("Helvetica", "", 9)
pdf.set_text_color(*TEXT)
pdf.multi_cell(0, 5.5,
    "FactGuard is a hybrid fake-news detection system combining a TF-IDF + Logistic Regression "
    "ML pipeline with a rule-based heuristics engine. The combined system achieved 75% accuracy "
    "and 100% fake recall on a 24-article fresh internet test set. However, the standalone ML model "
    "achieved only 50% accuracy with a very low 40.28% ROC-AUC, and the system produced 6 false "
    "positives on real technical/scientific news.\n\n"
    "This report identifies 12 concrete, prioritized improvements across model architecture, data, "
    "heuristics, explainability, deployment, and feature scope that would meaningfully advance the "
    "system toward production-grade misinformation detection.")
pdf.ln(3)

# ── Priority Summary Boxes ──
pdf.section_title("", "Improvement Summary by Priority", DARK_BG)
pdf.set_x(14)
for label, val, col in [
    ("CRITICAL", str(n_critical), DANGER),
    ("HIGH", str(n_high), WARN),
    ("MEDIUM", str(n_medium), ACCENT),
    ("LOW", str(n_low), CYAN),
    ("TOTAL", str(len(improvements)), DARK_BG),
]:
    bw, bh = 35, 20
    x, y = pdf.get_x(), pdf.get_y()
    pdf.set_fill_color(*col)
    pdf.rect(x, y, bw, bh, "F")
    pdf.set_xy(x, y + 2)
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(*WHITE)
    pdf.cell(bw, 9, val, align="C")
    pdf.set_xy(x, y + 12)
    pdf.set_font("Helvetica", "B", 6.5)
    pdf.cell(bw, 5, label, align="C")
    pdf.set_text_color(*TEXT)
    pdf.set_xy(x + bw + 4, y)
pdf.ln(28)

# ── Current System Weaknesses ──
pdf.section_title("", "Current System Weaknesses (from Evaluation)", DARK_BG)
weaknesses = [
    ("ML model is weak standalone",
     "50% accuracy, 16.67% recall, 40% AUC -- relies entirely on heuristics for performance."),
    ("High false positive rate",
     "6/12 real articles misclassified. Domain-specific vocabulary triggers false misinformation flags."),
    ("Static, non-adapting model",
     "Model trained on 2015-2018 data; cannot learn from new patterns or user corrections."),
    ("English-only & text-only",
     "No multilingual support; images, metadata, and source credibility are completely ignored."),
    ("No claim-level granularity",
     "Verdicts apply to entire articles; individual false claims cannot be identified."),
    ("Not production-ready",
     "Flask dev server; no containerization, caching, async workers, or rate limiting."),
]
for label, desc in weaknesses:
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(*DANGER)
    pdf.cell(58, 5.5, f"  {label}")
    pdf.set_font("Helvetica", "", 8.5)
    pdf.set_text_color(*TEXT)
    pdf.cell(0, 5.5, desc, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(2)

# ─── PAGE 2 -- Improvement Cards (Critical + High) ───────────────────────────
pdf.add_page()
pdf.section_title("", "Detailed Improvement Plans", DARK_BG)
pdf.set_font("Helvetica", "I", 8)
pdf.set_text_color(*MUTED)
pdf.cell(0, 5, "Each card shows: Problem  |  Proposed Solution  |  Expected Impact  |  Implementation Effort",
         new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(3)

for imp in improvements[:7]:
    pdf.improvement_card(*imp)

# ─── PAGE 3 -- Improvement Cards (Medium + Low) ──────────────────────────────
pdf.add_page()
pdf.section_title("", "Detailed Improvement Plans (continued)", DARK_BG)
pdf.ln(2)
for imp in improvements[7:]:
    pdf.improvement_card(*imp)

# ─── PAGE 4 -- Roadmap Timeline ──────────────────────────────────────────────
pdf.add_page()
pdf.section_title("", "Suggested Implementation Roadmap", ACCENT)

phases = [
    ("Phase 1 -- Quick Wins (1-2 Weeks)", DANGER, [
        "Apply probability calibration (Platt/isotonic) to existing model -- 2 hrs work, immediate AUC gain.",
        "Build domain vocabulary whitelist for Health, Science, Tech, Aviation -- reduces false positives fast.",
        "Expand evaluation dataset to 100+ samples for statistically reliable benchmarking.",
    ]),
    ("Phase 2 -- Model Upgrade (1-2 Months)", WARN, [
        "Integrate ClaimBuster / Google Fact Check API for per-claim verification.",
        "Add LIAR + FakeNewsNet datasets; re-train multi-source pipeline with balanced categories.",
        "Implement SHAP-based explainability to replace/augment LIME for consistent explanations.",
    ]),
    ("Phase 3 -- Deep Learning (2-4 Months)", ACCENT, [
        "Fine-tune DistilBERT / RoBERTa on the expanded multi-source labelled dataset.",
        "Integrate real-time URL source credibility scoring (MediaBias/FactCheck or NewsGuard API).",
        "Build active learning feedback loop so user corrections feed nightly retraining.",
    ]),
    ("Phase 4 -- Scale & Expand (4-6 Months)", CYAN, [
        "Add multilingual support via XLM-RoBERTa; prioritize Hindi and major Indian languages.",
        "Build and publish a REST API (OpenAPI spec) + Chrome/Firefox browser extension.",
        "Production deployment: Docker, Gunicorn, Nginx, Redis cache, Celery async task queue.",
        "Integrate image forensics (Error Level Analysis) for multi-modal misinformation detection.",
    ]),
]

for phase_title, col, tasks in phases:
    pdf.set_fill_color(*col)
    pdf.set_text_color(*WHITE)
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(0, 7, f"  {phase_title}", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    for task in tasks:
        pdf.set_text_color(*TEXT)
        pdf.set_font("Helvetica", "", 8.5)
        pdf.set_x(14)
        pdf.cell(6, 5.5, "->")
        pdf.cell(0, 5.5, task, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(3)

# ── Projected Metrics ──
pdf.section_title("", "Projected Performance After Improvements", ACCENT2)
pdf.set_font("Helvetica", "B", 8)
pdf.set_fill_color(*DARK_BG)
pdf.set_text_color(*WHITE)
for h, w in [("Metric", 55), ("Current", 35), ("After Phase 2", 45), ("After Phase 4", 45)]:
    pdf.cell(w, 7, h, fill=True, align="C")
pdf.ln()

rows = [
    ("Overall Accuracy",      "75.00%",  "~83%",  "~91%"),
    ("ML Standalone Accuracy","50.00%",  "~72%",  "~89%"),
    ("Recall (Fake)",         "100.00%", "100%",  "100%"),
    ("Precision (Fake)",      "66.67%",  "~78%",  "~90%"),
    ("ROC-AUC",               "40.28%",  "~65%",  "~88%"),
    ("False Positives (Real)","6 / 12",  "~3 / 12","~1 / 12"),
    ("Languages Supported",   "1 (EN)",  "1 (EN)", "5+ (multilingual)"),
    ("Source Verification",   "None",    "Domain", "Full URL scoring"),
]
for ri, row in enumerate(rows):
    fill = ri % 2 == 0
    pdf.set_fill_color(*LIGHT_ROW)
    pdf.set_text_color(*TEXT)
    pdf.set_font("Helvetica", "B" if ri == 0 else "", 8)
    widths = [55, 35, 45, 45]
    for ci, (cell, w) in enumerate(zip(row, widths)):
        if ci == 3:
            pdf.set_font("Helvetica", "B", 8)
            pdf.set_text_color(*ACCENT2)
        pdf.cell(w, 6.5, cell, fill=fill, align="C")
        pdf.set_font("Helvetica", "B" if ri == 0 else "", 8)
        pdf.set_text_color(*TEXT)
    pdf.ln()

pdf.ln(4)
pdf.set_font("Helvetica", "I", 7.5)
pdf.set_text_color(*MUTED)
pdf.multi_cell(0, 4.5,
    "Note: Projected metrics are estimates based on typical gains observed in literature for the proposed improvements. "
    "Actual gains depend on data quality, model selection, and implementation quality. "
    "All improvements should be validated against held-out test sets.")

out = ROOT_DIR / "FactGuard_Future_Improvements_Report.pdf"
pdf.output(str(out))
print(f"PDF saved: {out}")
