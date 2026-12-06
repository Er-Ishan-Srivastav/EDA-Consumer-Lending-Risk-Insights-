# Note for faculty

This submission implements an end-to-end exploratory and statistical analysis of the three supplied consumer-lending risk files. The applicant dataset is analyzed at customer/application grain; historical loan records are aggregated by `SK_ID_CURR` before joining so that one current applicant contributes one observation to applicant-level inference.

The workflow includes reproducible data preparation, missingness profiling, financial outlier assessment, employment-sentinel handling, univariate/bivariate/multivariate EDA, correlation analysis and ten inferential/diagnostic tests. Each hypothesis test records its null and alternative hypotheses, test rationale, assumptions, statistic, p-value and business interpretation in the notebook and `docs/hypothesis_testing_register.md`.

Key data decisions are documented. Raw CSVs are not overwritten. `DAYS_EMPLOYED = 365243` is treated as a sentinel/unavailable value rather than tenure. Only historical outcome counts are set to zero when no previous record exists; undefined averages and refusal rates remain missing. Extreme financial values are profiled, not deleted or winsorized.

The analysis finds an observed payment-difficulty rate of 8.07%. Mean annual income is not significantly different across outcome groups under Welch's t-test (p = 0.465), while the Mann-Whitney U sensitivity test detects a distribution/rank difference. External-score values and prior-refusal history are associated with the current outcome. Gender and education associations are reported only for portfolio-level fairness monitoring and are not recommended as direct approval or pricing rules.

The assignment's requested industry-benchmark comparison cannot be estimated from the supplied files because no benchmark rate or aligned peer population is included. This is identified as a data gap rather than filled with an unsupported number.

The Colab-ready notebook, source code, tests, compact outputs, detailed statistical register, PDF report and executive presentation are included in the submission package. Full raw datasets and large row-level feature exports belong in the shared Drive folder rather than Git history.