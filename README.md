# Loan Default Risk — Mini Project

**Goal:** Explore drivers of default risk and train a simple baseline model to help a bank prioritize collections / underwriting.

## Data
- Source: UCI Default of Credit Card Clients (Taiwan), 30,000 rows.
- Target: `default` (0/1). Base default rate: **22.1%**.

## Method
- EDA: class balance, missingness (none found), numeric snapshot.
- Models: Logistic Regression (baseline) and Random Forest (comparison).
- Metrics: ROC-AUC; thresholding at **top 10% risk** for a practical operating point.

## Results
- **ROC-AUC** — Logistic: **0.759** | Random Forest: **0.760** (similar performance).
- **Operating point (top 10% risk)** — Precision: **67.0%**, Recall: **30.3%** (threshold = 0.8313; **600** flagged out of **6000** test cases).

### Key Drivers
- Logistic (toward default↑): **PAY_6_4, PAY_2_5, PAY_3_6, PAY_0_3, PAY_0_2**
- Logistic (protective↓): **PAY_0_0, PAY_0_-2, PAY_4_5, EDUCATION_0, MARRIAGE_0**
- RF top features: see `figs/05_rf_importances.csv` (chart below).

## Figures
- Class balance: `figs/01_class_balance.png`
- ROC (logistic): `figs/03_roc_logit.png`
- ROC compare: `figs/04_roc_compare.png`
- RF importances: `figs/05_rf_importances.png`
- Logit coefficients: `figs/06_logit_coeffs_barh.png`

## Repro
    pip install -r requirements.txt
    jupyter notebook
    # open notebooks/loan_default_baseline.ipynb

## Next Steps
- Calibrate probabilities; cost-sensitive thresholding by collections capacity.
- Add monotonic constraints / GBMs; perform stability checks by time.
- Build a simple SQL dashboard with default rates by key segments.
