# Demo video script (5-7 minutes)

## Suggested recording flow

1. **Business problem (25-30 sec):** Explain the objective: identify applicant and historical-credit patterns associated with payment difficulty while reducing unnecessary rejection of creditworthy customers.
2. **Source data and grain (40 sec):** Show the three assignment files, row counts and metadata dictionary. Explain `SK_ID_CURR` and why previous applications are aggregated to customer level before joining.
3. **Cleaning and quality (60 sec):** Show `data_cleaning.py`, the quality summary and outlier profile. Highlight raw-data preservation, missingness, financial upper-tail profiling and the `DAYS_EMPLOYED = 365243` sentinel. Explain why no-history counts become zero while undefined averages/rates remain missing.
4. **Univariate and bivariate EDA (90 sec):** Walk through target balance, age, income, requested credit, annuity, employment tenure, education, income quintiles, housing, occupation and external-score differences.
5. **Multivariate and history analysis (55 sec):** Show income x credit x outcome, age x occupation x outcome, housing/property x external scores, correlation analysis and prior-refusal segments.
6. **Hypothesis testing (75 sec):** Open the test results table and the `docs/hypothesis_testing_register.md` register. Highlight the non-significant income mean test (p = 0.465), significant income-rank sensitivity result, external-score difference, prior-refusal association, gender two-proportion z-test, chi-square tests, Levene diagnostics and Welch ANOVA. Explain that statistical significance is not causality or practical materiality.
7. **Recommendations and benchmark limitation (55 sec):** Present the tiered review strategy, affordability checks, neutral documentation routes, employment verification and fairness safeguards. Explain why the industry benchmark test cannot be estimated from the supplied files.
8. **Submission close (15 sec):** Show the public GitHub repository, Colab notebook, PDF report, PDF presentation and Drive folder.

## Recording checklist

- Start from a clean browser window and hide personal notifications.
- Run notebook cells in sequence or show the saved summary outputs; do not wait for the full dataset load while recording.
- Make the test register and PDF charts readable at full screen.
- Show the Drive folder sharing setting as **Anyone with the link - Viewer** before copying the submission URL.
- Keep the recording focused on the actual analysis; do not imply that an unbuilt production credit model is part of this EDA project.