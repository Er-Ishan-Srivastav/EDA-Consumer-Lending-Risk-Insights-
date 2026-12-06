# Methodology and data decisions

## Data grain and join
- Applicant table: one row per `SK_ID_CURR` (307,511 rows).
- Previous-loan table: one row per `SK_ID_PREV` (1,670,214 rows).
- Previous-loan fields are aggregated by `SK_ID_CURR` before joining to the applicant table. This prevents pseudo-replication from treating multiple historic applications by one customer as independent current applicants.

## Data quality controls
- Confirm row counts, column counts, unique IDs, target distribution, and missingness.
- Preserve raw source CSVs; all transformations create derived data.
- Convert `DAYS_BIRTH` to age in years using `-DAYS_BIRTH / 365.25`.
- Treat `DAYS_EMPLOYED = 365243` as a special sentinel, mark employment tenure missing, and preserve a separate status flag.
- Derive credit-to-income and annuity-to-income ratios. These are descriptive exposure indicators, not affordability policy cut-offs.
- Do not replace every missing value by zero. After a left join, prior-application and prior-outcome counts are set to zero only when no linked historical record exists. Continuous averages and the refusal rate remain missing when undefined; `HAS_PREVIOUS_APPLICATIONS` and `HAS_PRIOR_REFUSAL` preserve the distinction.
- Profile the upper tail of income, credit, annuity and goods-price values using percentile summaries. Extreme source records are retained; 99th-percentile caps are display-only for selected charts, not data edits.
- Housing/building variables with high missingness are profiled before any model inclusion. No blanket deletion based on missingness.

## Statistical inference
- Welch t-test compares group means without assuming equal variances.
- Mann–Whitney U is a rank-based distributional sensitivity test.
- Chi-square tests examine associations between categorical variables and `TARGET`.
- Previous loan rows are aggregated at customer level prior to testing.
- `alpha = 0.05`. Report p-values with observed rates and explain that association does not establish causality.
- The very small `XNA` gender category is excluded from the two-category F/M chi-square and z-test calculations; it is retained in the data-quality profile. Demographic findings are not underwriting recommendations.
- Do not claim gender or education causes payment difficulty. Do not use protected or sensitive characteristics as direct lending decision rules.

## Scope and caveats
The assignment-provided `TARGET` is a proxy for payment difficulty under its data definition, not necessarily a lifetime default or a regulatory default definition. Analysis is observational and unadjusted unless explicitly stated. The dataset is class-imbalanced (about 8.1% positive class), so accuracy is not an adequate stand-alone measure for any future model.

## Reproducibility
Use `python data_cleaning.py --data-dir data/raw --output-dir outputs`. The script recreates the derived tables and quality profile from raw inputs.