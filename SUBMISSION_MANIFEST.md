# Submission Manifest

**Project:** Consumer Lending Risk Insights Through Data-Driven Analytics

## Required submission fields
- **GitHub repository:** https://github.com/Er-Ishan-Srivastav/EDA-Consumer-Lending-Risk-Insights-
- **Google Drive folder:** https://drive.google.com/drive/u/1/folders/1FOZ0V9POh6hGGsIl_ylEZrVdVBjmgYM7
- **Colab notebook:** notebooks/consumer_lending_risk_analysis.ipynb
- **Demo video:** reports/Consumer_Lending_Risk_Insights_Demo.mp4 (included in the Drive/source bundle)
- **Note for faculty:** reports/Faculty_Note_Consumer_Lending_Risk_Insights.pdf (included in the Drive/source bundle)

## Reports
- Consumer_Lending_Risk_Insights_Report.pdf / .docx
- Consumer_Lending_Risk_Insights_Presentation.pdf / .pptx

## Reproducibility
Place the three original supplied CSV files under data/raw/ with their original filenames, install requirements.txt, then run:
```bash
python data_cleaning.py --data-dir data/raw --output-dir outputs
```
Open the notebook in Colab or Jupyter and execute its cells sequentially. See docs/colab_and_data_setup.md for Colab and Google Drive setup.

## Data interpretation and limitations
- TARGET=1 means payment difficulties under the source definition, not necessarily a legally confirmed charge-off.
- DAYS_EMPLOYED=365243 is treated as a sentinel/unavailable value, not a literal tenure.
- Previous applications are aggregated to applicant grain before joining.
- Zero previous application counts are distinct from undefined historical averages/rates, which remain missing.
- The industry benchmark comparison is not estimable because no comparable benchmark was supplied.
- Sensitive demographic associations are reported for monitoring/fairness review, not direct approval or pricing rules.
