"""Reproducible data preparation for the Consumer Lending Risk Insights case study.

The source CSVs are never modified. Derived customer-level features and quality
profiles are written to a separate output directory.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


def load_inputs(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load the two analysis tables and the supplied metadata dictionary."""
    data_dir = Path(data_dir)
    required = [
        data_dir / "credit_risk_applicants.csv",
        data_dir / "credit_risk_previous_loans.csv",
        data_dir / "credit_risk_metadata.csv",
    ]
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        raise FileNotFoundError("Missing required dataset file(s): " + ", ".join(missing))

    app = pd.read_csv(required[0], encoding="cp1252")
    prev = pd.read_csv(required[1], encoding="cp1252")
    metadata = pd.read_csv(required[2], encoding="cp1252")
    return app, prev, metadata


def engineer_applicants(app: pd.DataFrame) -> pd.DataFrame:
    """Create interpretable applicant features without altering raw columns."""
    required = {
        "DAYS_BIRTH", "DAYS_EMPLOYED", "AMT_CREDIT", "AMT_INCOME_TOTAL",
        "AMT_ANNUITY", "EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3",
    }
    absent = required.difference(app.columns)
    if absent:
        raise KeyError(f"Applicant data is missing required columns: {sorted(absent)}")

    out = app.copy()
    out["AGE_YEARS"] = -out["DAYS_BIRTH"] / 365.25

    # 365243 is a special sentinel, not a plausible employment duration.
    employment_sentinel = out["DAYS_EMPLOYED"].eq(365243)
    out["EMPLOYMENT_YEARS"] = np.where(
        employment_sentinel, np.nan, -out["DAYS_EMPLOYED"] / 365.25
    )
    out["EMPLOYMENT_STATUS_FLAG"] = np.where(
        employment_sentinel, "Sentinel / unavailable", "Recorded tenure"
    )

    income_denominator = out["AMT_INCOME_TOTAL"].replace(0, np.nan)
    out["CREDIT_TO_INCOME"] = out["AMT_CREDIT"] / income_denominator
    out["ANNUITY_TO_INCOME"] = out["AMT_ANNUITY"] / income_denominator
    score_cols = ["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]
    out["EXT_SOURCE_MEAN"] = out[score_cols].mean(axis=1)
    return out


def aggregate_previous_loans(prev: pd.DataFrame) -> pd.DataFrame:
    """Aggregate repeated historical applications to one row per customer.

    Count features are zero when no prior applications exist after the later
    left join. Continuous averages and rates remain missing when undefined.
    """
    required = {
        "SK_ID_PREV", "SK_ID_CURR", "NAME_CONTRACT_STATUS", "AMT_CREDIT",
        "AMT_APPLICATION", "CNT_PAYMENT",
    }
    absent = required.difference(prev.columns)
    if absent:
        raise KeyError(f"Previous-loan data is missing required columns: {sorted(absent)}")

    # Numeric indicator columns avoid Python-level groupby lambdas on 1.67M rows.
    work = prev[[
        "SK_ID_PREV", "SK_ID_CURR", "NAME_CONTRACT_STATUS", "AMT_CREDIT",
        "AMT_APPLICATION", "CNT_PAYMENT",
    ]].copy()
    status = work["NAME_CONTRACT_STATUS"]
    work["_REFUSED"] = status.eq("Refused").astype("int8")
    work["_APPROVED"] = status.eq("Approved").astype("int8")
    work["_CANCELLED"] = status.eq("Canceled").astype("int8")
    work["_UNUSED"] = status.eq("Unused offer").astype("int8")

    grouped = work.groupby("SK_ID_CURR", sort=False).agg(
        PREV_APPLICATION_COUNT=("SK_ID_PREV", "count"),
        PREV_REFUSAL_COUNT=("_REFUSED", "sum"),
        PREV_APPROVAL_COUNT=("_APPROVED", "sum"),
        PREV_CANCELLED_COUNT=("_CANCELLED", "sum"),
        PREV_UNUSED_COUNT=("_UNUSED", "sum"),
        PREV_AVG_CREDIT=("AMT_CREDIT", "mean"),
        PREV_AVG_APPLICATION=("AMT_APPLICATION", "mean"),
        PREV_AVG_PAYMENT_COUNT=("CNT_PAYMENT", "mean"),
    ).reset_index()
    grouped["PREV_REFUSAL_RATE"] = (
        grouped["PREV_REFUSAL_COUNT"] / grouped["PREV_APPLICATION_COUNT"].replace(0, np.nan)
    )
    return grouped



def join_previous_features(app: pd.DataFrame, prev_features: pd.DataFrame) -> pd.DataFrame:
    """Left-join history to applicants while preserving undefined metrics as NaN."""
    combined = app[["SK_ID_CURR", "TARGET"]].merge(
        prev_features, on="SK_ID_CURR", how="left", validate="one_to_one"
    )
    count_cols = [
        "PREV_APPLICATION_COUNT", "PREV_REFUSAL_COUNT", "PREV_APPROVAL_COUNT",
        "PREV_CANCELLED_COUNT", "PREV_UNUSED_COUNT",
    ]
    for column in count_cols:
        if column in combined:
            combined[column] = combined[column].fillna(0).astype("int64")
    combined["HAS_PREVIOUS_APPLICATIONS"] = combined["PREV_APPLICATION_COUNT"].gt(0).astype("int8")
    combined["HAS_PRIOR_REFUSAL"] = combined["PREV_REFUSAL_COUNT"].gt(0).astype("int8")
    return combined


def _outlier_profile(app: pd.DataFrame) -> dict[str, Any]:
    """Describe upper-tail values; retain raw records rather than trimming them."""
    profile: dict[str, Any] = {}
    for column in ["AMT_INCOME_TOTAL", "AMT_CREDIT", "AMT_ANNUITY", "AMT_GOODS_PRICE"]:
        if column not in app:
            continue
        series = pd.to_numeric(app[column], errors="coerce").dropna()
        if series.empty:
            continue
        p99 = float(series.quantile(0.99))
        profile[column] = {
            "min": float(series.min()),
            "median": float(series.median()),
            "p99": p99,
            "max": float(series.max()),
            "records_above_p99": int((series > p99).sum()),
            "negative_records": int((series < 0).sum()),
        }
    return profile


def build_quality_summary(app: pd.DataFrame, prev: pd.DataFrame, metadata: pd.DataFrame) -> dict[str, Any]:
    """Return auditable size, target, missingness, anomaly and outlier diagnostics."""
    applicant_ids_unique = not app["SK_ID_CURR"].duplicated().any()
    previous_ids_unique = not prev["SK_ID_PREV"].duplicated().any()
    sentinel_count = int(app["DAYS_EMPLOYED"].eq(365243).sum())
    target_values = set(app["TARGET"].dropna().unique().tolist())

    return {
        "applicant_rows": int(len(app)),
        "applicant_columns": int(app.shape[1]),
        "previous_loan_rows": int(len(prev)),
        "previous_loan_columns": int(prev.shape[1]),
        "metadata_rows": int(len(metadata)),
        "target_counts": {str(int(k)): int(v) for k, v in app["TARGET"].value_counts(dropna=False).items()},
        "observed_payment_difficulty_rate": float(app["TARGET"].mean()),
        "duplicate_applicant_ids": int(app["SK_ID_CURR"].duplicated().sum()),
        "duplicate_previous_loan_ids": int(prev["SK_ID_PREV"].duplicated().sum()),
        "employment_sentinel_rows": sentinel_count,
        "employment_sentinel_share": float(sentinel_count / len(app)) if len(app) else 0.0,
        "top_applicant_missingness": app.isna().mean().sort_values(ascending=False).head(20).to_dict(),
        "top_previous_missingness": prev.isna().mean().sort_values(ascending=False).head(20).to_dict(),
        "previous_status_counts": {str(k): int(v) for k, v in prev["NAME_CONTRACT_STATUS"].value_counts(dropna=False).items()},
        "financial_outlier_profile": _outlier_profile(app),
        "quality_checks": {
            "applicant_ids_unique": bool(applicant_ids_unique),
            "previous_loan_ids_unique": bool(previous_ids_unique),
            "target_is_binary": bool(target_values.issubset({0, 1})),
            "credit_amount_nonnegative": bool((app["AMT_CREDIT"].dropna() >= 0).all()),
            "income_nonnegative": bool((app["AMT_INCOME_TOTAL"].dropna() >= 0).all()),
        },
        "outlier_treatment": "Extreme financial values are profiled, not deleted or winsorized; visual caps are display-only.",
    }


def run(data_dir: Path, output_dir: Path) -> tuple[pd.DataFrame, ...]:
    """Run reproducible feature preparation and export analyst-facing tables."""
    data_dir, output_dir = Path(data_dir), Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading source datasets from {data_dir} ...", flush=True)
    app, prev, metadata = load_inputs(data_dir)
    print(f"Loaded applicants={len(app):,}, previous applications={len(prev):,}, metadata entries={len(metadata):,}.", flush=True)
    quality = build_quality_summary(app, prev, metadata)
    app_features = engineer_applicants(app)
    print("Aggregating previous applications to customer grain ...", flush=True)
    prev_features = aggregate_previous_loans(prev)
    print(f"Created history features for {len(prev_features):,} customers.", flush=True)

    # Preserve undefined historical averages/rates as NaN; only event counts are 0
    # when a current applicant has no linked previous-application record.
    combined = join_previous_features(app, prev_features)

    selected = [
        "SK_ID_CURR", "TARGET", "CODE_GENDER", "NAME_EDUCATION_TYPE", "NAME_FAMILY_STATUS",
        "NAME_HOUSING_TYPE", "NAME_INCOME_TYPE", "OCCUPATION_TYPE", "AMT_INCOME_TOTAL",
        "AMT_CREDIT", "AMT_ANNUITY", "AMT_GOODS_PRICE", "DAYS_BIRTH", "AGE_YEARS",
        "DAYS_EMPLOYED", "EMPLOYMENT_YEARS", "EMPLOYMENT_STATUS_FLAG", "EXT_SOURCE_1",
        "EXT_SOURCE_2", "EXT_SOURCE_3", "EXT_SOURCE_MEAN", "CREDIT_TO_INCOME",
        "ANNUITY_TO_INCOME", "FLAG_OWN_CAR", "FLAG_OWN_REALTY",
    ]
    print("Writing derived outputs ...", flush=True)
    app_features[selected].to_csv(output_dir / "applicant_eda_features.csv", index=False)
    prev_features.to_csv(output_dir / "previous_loan_customer_summary.csv", index=False)
    combined.to_csv(output_dir / "applicant_previous_loan_features.csv", index=False)

    (output_dir / "data_quality_summary.json").write_text(
        json.dumps(quality, indent=2, allow_nan=False), encoding="utf-8"
    )

    category_columns = [
        "CODE_GENDER", "NAME_EDUCATION_TYPE", "NAME_FAMILY_STATUS", "NAME_HOUSING_TYPE",
        "OCCUPATION_TYPE", "NAME_INCOME_TYPE", "ORGANIZATION_TYPE",
    ]
    for column in category_columns:
        if column not in app:
            continue
        table = app.groupby(column, dropna=False)["TARGET"].agg(
            applicants="count", payment_difficulty_rate="mean"
        ).reset_index()
        table.to_csv(output_dir / f"default_rate_by_{column.lower()}.csv", index=False)

    print(f"Completed. Outputs saved under {output_dir.resolve()}.", flush=True)
    return app, prev, app_features, prev_features, combined


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    run(args.data_dir, args.output_dir)


if __name__ == "__main__":
    main()