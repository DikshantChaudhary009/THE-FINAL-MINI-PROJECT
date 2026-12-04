# FactGuard — AI Fake News & Misinformation Detection Platform

FactGuard is a modular AI fact-checking and misinformation detection platform. It combines a rule-based NLP heuristic engine, a machine learning classifier (TF-IDF + Logistic Regression), explainable AI (XAI) token-level attribution, and local SQLite persistence for user accounts and verification history.

---

## Project Structure

```text
FactGuard/
├── README.md                              # Project overview, setup, and usage guide
├── requirements.txt                       # Python dependencies
├── config.py                              # Centralized paths, weights, and secret key config
├── run.py                                 # Primary entry point to launch the web server
├── app.py                                 # WSGI / Flask compatibility wrapper
├── cli.py                                 # Unified CLI (train, predict, interactive, db-inspect)
│
├── frontend/                              # Web UI (HTML, CSS, JavaScript, assets)
│   ├── index.html                         # Main single-page application
│   ├── assets/                            # Images and static media
│   ├── css/                               # Modular stylesheets (main.css, components.css)
│   └── js/                                # Frontend modules (api.js, auth.js, ui.js, app.js)
│
├── backend/                               # Flask API & SQLite Persistence Layer
│   ├── web/                               # HTTP blueprints (auth, analysis, history, utils)
│   └── db/                                # SQLite connection manager, schema, and repositories
│
├── engines/                               # Core AI, ML, NLP & Scraping Engines
│   ├── detector.py                        # Hybrid detection coordinator (ML + Heuristics)
│   ├── ml_pipeline.py                     # TF-IDF + Logistic Regression training & inference
│   ├── heuristics.py                      # Rule-based pattern matching and credibility scoring
│   ├── explainability.py                  # XAI feature/token contribution explainer
│   ├── lexicons.py                        # Cached loader for JSON rule lexicons
│   └── scraper.py                         # Article URL fetcher and text extractor
│
├── data/                                  # Datasets & Rule Lexicons
│   ├── sample_dataset.csv                 # Balanced labeled sample dataset
│   ├── internet_benchmark_dataset.csv     # Internet evaluation benchmark dataset
│   ├── fresh_random_internet_test.csv     # Fresh random web test set
│   └── lexicons/                          # JSON dictionaries (clickbait, domains, patterns)
│
├── scripts/                               # Utility, Benchmark & Report Generation Scripts
│   ├── fake_news_detector.py              # Backward-compatible CLI / detector facade
│   ├── check_database.py                  # Inspect saved users and history in database.db
│   ├── eval_internet_benchmark.py         # Run evaluation on internet_benchmark_dataset.csv
│   ├── eval_fresh_random_internet.py      # Run evaluation on fresh_random_internet_test.csv
│   ├── generate_report_pdf.py             # Generate evaluation PDF report
│   └── generate_future_improvements_pdf.py# Generate future improvements PDF report
│
├── docs/                                  # Research Papers, Architecture Plans & Reports
│   ├── aifakenewsdetectorresearchpaper2024.pdf
│   ├── factguard_architecture_redesign_plan.md
│   ├── FactGuard_Evaluation_Report.pdf
│   ├── FactGuard_Future_Improvements_Report.pdf
│   └── *.txt                              # Saved evaluation run outputs
│
└── tests/                                 # Automated Unit & Integration Tests (pytest)
    ├── test_auth.py
    ├── test_detector.py
    ├── test_explainability.py
    ├── test_heuristics.py
    └── test_web_api.py
```

---

## Quickstart

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Web Application
```bash
python run.py
```
*(or `python app.py`)*

Then open **http://127.0.0.1:5000** in your browser.

---

## Command Line Interface (CLI)

### Train the ML Model
```bash
# Train on the bundled dataset (or large local datasets if present)
python cli.py train

# Or train on a custom CSV dataset (columns: text, label)
python cli.py train --data path/to/dataset.csv
```
*(Note: Large raw training datasets such as `Fake.csv`, `True.csv`, and `data/welfake.parquet` are excluded via `.gitignore` to keep the repository lightweight. The bundled `data/sample_dataset.csv` works out of the box.)*

### Predict & Classify News
```bash
# Classify a claim directly
python cli.py predict --text "Scientists publish study on Mars geology in Nature journal."

# Classify an article from a file
python cli.py predict --file article.txt
```

### Interactive Terminal Mode
```bash
python cli.py interactive
```

### Inspect Database (Users & Saved Analyses)
```bash
python cli.py db-inspect
```

---

## Utility & Evaluation Scripts

Run any script from the project root:
```bash
python scripts/eval_internet_benchmark.py
python scripts/eval_fresh_random_internet.py
python scripts/check_database.py
```

---

## Running Automated Tests

```bash
python -m pytest -v
```
All automated tests covering heuristics, XAI explainability, hybrid detection, user authentication, SQLite repositories, and Flask API endpoints will execute and validate the system.
