<div align="center">

# Consumer Lending Risk Insights
### A data-driven credit risk exploration and statistical validation project

**Exploratory Data Analysis · Customer Risk Profiling · Hypothesis Testing · Lending Policy Recommendations**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)]()
[![Analysis](https://img.shields.io/badge/Analysis-EDA%20%2B%20Statistics-0A7B66)]()
[![Status](https://img.shields.io/badge/Project-Reproducible-6C63FF)]()
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Er-Ishan-Srivastav/EDA-Consumer-Lending-Risk-Insights-/blob/main/notebooks/consumer_lending_risk_analysis.ipynb)

</div>

---

## Executive overview

This project examines consumer loan applicants and their historical loan applications to identify observable patterns associated with payment difficulty. It combines applicant-level demographic, financial, employment and external-score information with a customer-level summary of previous lending outcomes.

The analysis is designed to answer a practical risk-management question:

> Which applicant and historical-credit attributes are associated with payment difficulty, and how should a lender use those signals without creating avoidable false rejections or unfair treatment?

The supplied data contains **307,511 current applicants** and **1,670,214 historical loan applications**. In the applicant sample, **24,825 records (8.07%)** have `TARGET = 1`, while **282,686 (91.93%)** have `TARGET = 0`.

`TARGET = 1` means payment difficulties as defined in the supplied data dictionary; it should not be casually described as a legally confirmed charge-off or lifetime default.

## Project deliverables

**Reports, presentation, narrated demo, source data and full analytical exports:** [Google Drive submission folder](https://drive.google.com/drive/u/1/folders/1FOZ0V9POh6hGGsIl_ylEZrVdVBjmgYM7). The folder is shared as Anyone with the link → Viewer. The extracted raw data is approximately 571 MB, so raw CSVs and large row-level exports are kept outside Git history.

| Deliverable | Location |
|---|---|
| Reproducible data preparation | `data_cleaning.py`, `src/data_cleaning.py` |
| Full analysis notebook | `notebooks/consumer_lending_risk_analysis.ipynb` |
| Statistical tests and full test register | Notebook + `outputs/hypothesis_test_results.json` + `docs/hypothesis_testing_register.md` |
| Data quality outputs | `outputs/data_quality_summary.json` |
| Applicant-level derived features (generated locally) | `outputs/applicant_eda_features.csv` |
| Customer-level previous-loan aggregation (generated locally) | `outputs/previous_loan_customer_summary.csv` |
| Joined customer feature table (generated locally) | `outputs/applicant_previous_loan_features.csv` |
| Additional Colab / Drive setup | `docs/colab_and_data_setup.md` |
| Charts | Project source package and full analytical outputs bundle in Drive |
| Business interpretation and policy | `docs/business_recommendations.md` |
| Technical methodology | `docs/methodology.md` |
| Full hypothesis-test register | `docs/hypothesis_testing_register.md` |
| Faculty note | Drive submission folder (PDF) + `docs/faculty_note.md` |
| Demo video and guide | Drive submission folder (MP4) + `docs/demo_script.md` |

## Business questions addressed

1. What does the applicant population look like across income, requested credit, age, education, occupation and employment history?
2. How do applicant characteristics differ between `TARGET = 1` and `TARGET = 0`?
3. Which external score and previous-loan-history signals show the strongest unadjusted association with payment difficulty?
4. Are observed differences statistically significant under appropriate hypothesis tests?
5. How can risk signals improve review and verification while preserving fair access to credit?

## Key findings from the supplied data

- The observed payment-difficulty rate is **8.07%**. The target is imbalanced, so raw accuracy alone would be a poor evaluation metric for any later predictive model.
- Mean annual income is not statistically different between target groups under a Welch t-test (`p ≈ 0.465`). Income alone is not supported as a differentiator of group means; distributions are highly skewed and should be assessed with robust statistics.
- The observed mean external scores are materially lower for applicants with `TARGET = 1`. External scores are promising risk indicators, but require calibration, explainability and fairness checks before operational use.
- Applicants with one or more previous refusals show a higher observed current payment-difficulty rate than applicants without a previous refusal. Previous-loan data must be aggregated at `SK_ID_CURR` before analysis so repeated historical applications are not mistaken for independent customers.
- The special `DAYS_EMPLOYED = 365243` value occurs in **18.01%** of applicants. It is treated as a sentinel / unavailable value, not as an employment tenure of hundreds of years.
- Missingness is concentrated in building and housing attributes in the applicant dataset and in selected previous-loan rate/down-payment/date fields. Missing values are profiled and preserved; no blanket row deletion is applied. When an applicant has no historical loan record, only the prior-application counts are set to zero; undefined average amounts and refusal rates remain missing and a history-presence flag is provided.

## Repository structure

```text
.
├── docs/
│   ├── business_recommendations.md
│   ├── methodology.md
│   ├── hypothesis_testing_register.md
│   ├── colab_and_data_setup.md
│   ├── faculty_note.md
│   └── demo_script.md
├── notebooks/
│   └── consumer_lending_risk_analysis.ipynb  # executed, with saved outputs
├── outputs/
│   ├── data_quality_summary.json
│   ├── hypothesis_test_results.csv / .json
│   ├── notebook_execution_summary.json
│   └── compact analytical summaries
├── reports/
│   ├── Consumer_Lending_Risk_Insights_Report.pdf / .docx
│   ├── Consumer_Lending_Risk_Insights_Presentation.pdf / .pptx
│   └── Faculty_Note_Consumer_Lending_Risk_Insights.pdf
├── src/data_cleaning.py
├── tests/test_data_cleaning.py
├── data_cleaning.py
├── requirements.txt
├── SUBMISSION_MANIFEST.md
└── README.md
```

The source report, faculty note and presentation are committed in `reports/` as downloadable PDF/PDF and editable Office documents. The demo MP4, original source CSVs and large row-level feature exports are kept in the linked Drive bundles to avoid bloating Git history.

## Notebook execution verification

The committed notebook was executed from top to bottom against the full supplied datasets. All **14 of 14 code cells** have execution counts, **36 cell outputs** are saved in the notebook, and **zero error outputs** remain. A machine-readable verification summary is in `outputs/notebook_execution_summary.json`.

## Run locally

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python data_cleaning.py --data-dir data/raw --output-dir outputs
jupyter lab
```

Open `notebooks/consumer_lending_risk_analysis.ipynb` and run all cells from top to bottom.

## Data placement

The repository expects the three supplied CSVs under `data/raw/`. They are excluded from Git because the combined extracted inputs are roughly 571 MB; place the source archive or extracted files in the Drive submission folder and copy them into this path before running locally:

- `credit_risk_applicants.csv`
- `credit_risk_previous_loans.csv`
- `credit_risk_metadata.csv`

The raw datasets are not regenerated, sampled or silently altered by the cleaning script. The repository includes the notebook, source code, tests, compact analytical outputs and charts. The full row-level feature exports are regenerated locally and should be stored in Drive rather than Git history. For Colab, follow `docs/colab_and_data_setup.md` and set `DATA_DIR` to the folder containing all three CSVs.

## Statistical approach

The notebook and statistical register include:
- Univariate, bivariate and multivariate profiling, including income × credit × outcome, age × occupation × outcome, and housing/property × external-score views
- Target-wise comparisons, income quintiles, housing and occupation segments, external scores and numeric correlations
- Welch independent-samples t-tests (income and composite external score)
- Mann–Whitney U distributional sensitivity test for skewed income
- Chi-square independence tests (gender, education and prior refusal)
- Two-proportion z-test for F/M outcome-rate monitoring
- Levene variance diagnostics and Welch one-way ANOVA for external scores across prior-refusal groups
- A documented industry benchmark question, marked not estimable because no comparable benchmark was supplied
- Explicit null/alternative hypotheses, test rationale, assumptions, statistics, p-values and plain-language business conclusions

A significance threshold of 5% is used for the educational hypothesis tests. Statistical significance is not equivalent to practical significance or causation. Very large samples can produce small p-values for modest effects; always review the observed group rates and the business impact.

## Responsible lending and limitations

This is an exploratory, observational case study—not a production credit score, automated underwriting system, or legal compliance opinion. Demographic fields such as gender, age, family status and education can be legally or ethically sensitive depending on jurisdiction and use. Their associations are reported for portfolio understanding and fairness review, not recommended as direct approval, pricing or adverse-action criteria.

A production model would require point-in-time feature governance, out-of-time validation, leakage controls, calibration, stability monitoring, explainability, adverse-action reason codes, privacy/security review and documented fair-lending approval.

## Data provenance

The project uses the three files supplied with the assignment and follows the supplied `credit_risk_metadata.csv` dictionary for field meaning. No external credit bureau data or additional customer information is introduced.