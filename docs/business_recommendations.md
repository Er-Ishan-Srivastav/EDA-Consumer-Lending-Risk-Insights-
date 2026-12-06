# Business recommendations: consumer lending risk

## What the evidence supports
1. **Prior-credit-history review:** prior refusal history is associated with a higher observed current payment-difficulty rate. Add a structured review of prior application outcomes, recency and reason codes, but do not auto-decline solely because another lender refused the applicant.
2. **External-score corroboration:** the external-score features are lower on average among payment-difficulty cases. Use them as corroborating indicators after verifying score provenance, coverage, calibration and fair-lending impact. Avoid a single opaque hard cut-off.
3. **Affordability assessment:** evaluate credit-to-income and annuity-to-income ratios alongside verified income, existing obligations and repayment capacity. The dataset does not establish an optimal ratio threshold; thresholds must be calibrated and independently validated.
4. **Employment information quality:** 18.01% of applicants contain the `DAYS_EMPLOYED = 365243` sentinel. Improve data capture and use a neutral “employment information unavailable” workflow; do not interpret the sentinel as long employment or assume unemployment.
5. **Missing-property information:** building/housing attributes have substantial missingness. Avoid treating missing property data as negative evidence; assess whether missingness reflects data collection pathways and whether the feature adds stable incremental value.
6. **Manual-review design:** create a tiered review process combining affordability, external scores, verified documentation and historical repayment indicators. Provide alternative evidence routes for applicants with thin or incomplete histories.

## Avoid these practices
- Do not use gender, age, family status or education directly as approval, pricing or adverse-action rules based on these exploratory associations.
- Do not reject an applicant automatically based on previous refusal count.
- Do not present a p-value as proof of causality or business materiality.
- Do not use the observed portfolio rate as an industry benchmark. The assignment asks a benchmark comparison, but no industry benchmark is supplied in the resources; obtain a cited, comparable benchmark and aligned target definition before making that claim.
- Do not choose interest rates from EDA alone. Pricing requires loss estimates, funding/operating costs, capital requirements, legal constraints and validated risk models.

## Proposed decision workflow
**Step 1 — completeness and identity checks:** resolve missing and anomalous values through neutral document/data verification.

**Step 2 — affordability:** calculate income, requested credit, annuity burden and existing debt obligations from verified, current information.

**Step 3 — risk corroboration:** review external scores and prior application outcomes for consistency and possible data errors.

**Step 4 — tiered outcome:** approve, refer for manual review, or decline using approved policy thresholds and documented reason codes. An applicant with limited history should not be automatically equated with a high-risk applicant.

**Step 5 — monitoring:** track approval rate, payment-difficulty rate, false declines, calibration, overrides, missingness, population stability and outcomes across relevant groups under legal/fairness governance.

## Further work before production
- Build a baseline interpretable logistic-regression model and compare it with a tree-based challenger.
- Use time-aware train/validation/test splits and avoid leakage from post-decision fields.
- Evaluate PR-AUC, ROC-AUC, recall at policy-defined capacity, precision, calibration and expected loss—not accuracy alone.
- Establish fairness assessment and adverse-action explanations before any operational deployment.


## Mapping to the requested business levers

| Business lever | Evidence-led recommendation | Guardrail |
|---|---|---|
| Loan approval criteria | Use verified affordability, external-score corroboration and customer-level repayment history in a documented tiered review process. | No universal cut-off is supported by this EDA; validate thresholds out of time before deployment. |
| Customer profiling | Segment by file completeness, affordability indicators, external-score coverage and prior-history depth. | Avoid turning demographic associations into individual risk penalties. |
| Interest-rate adjustments | Consider risk-tier pricing only after a calibrated loss model and full cost-of-funds / capital / operating-cost analysis exist. | Do not derive pricing grids from p-values or unadjusted EDA. |
| Required documentation | Request neutral evidence to fill material gaps (income proof, current obligations, identity consistency, and alternative evidence for thin-file customers). | Missing data is not itself evidence of inability to repay. |
| Employment verification | When `DAYS_EMPLOYED = 365243` or employment tenure is absent, route to a standard verification path and retain an unavailable status until resolved. | Never read the sentinel as 1,000+ years of work or infer unemployment from the sentinel. |