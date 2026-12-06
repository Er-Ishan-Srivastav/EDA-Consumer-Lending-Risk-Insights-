import sys
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.data_cleaning import engineer_applicants, aggregate_previous_loans, join_previous_features

def test_employment_sentinel_is_not_treated_as_tenure():
    frame = pd.DataFrame({
        "DAYS_BIRTH": [-10000, -12000],
        "DAYS_EMPLOYED": [365243, -3650],
        "AMT_CREDIT": [100, 200],
        "AMT_INCOME_TOTAL": [50, 100],
        "AMT_ANNUITY": [10, 20],
        "EXT_SOURCE_1": [0.2, np.nan],
        "EXT_SOURCE_2": [0.3, 0.4],
        "EXT_SOURCE_3": [0.4, 0.5],
    })
    result = engineer_applicants(frame)
    assert np.isnan(result.loc[0, "EMPLOYMENT_YEARS"])
    assert result.loc[0, "EMPLOYMENT_STATUS_FLAG"] == "Sentinel / unavailable"
    assert round(result.loc[1, "EMPLOYMENT_YEARS"], 2) == 9.99
    assert round(result.loc[0, "AGE_YEARS"], 2) > 27

def test_previous_loans_aggregate_by_customer():
    frame = pd.DataFrame({
        "SK_ID_PREV": [1, 2, 3],
        "SK_ID_CURR": [100, 100, 200],
        "NAME_CONTRACT_STATUS": ["Approved", "Refused", "Approved"],
        "AMT_CREDIT": [1000, 2000, 3000],
        "AMT_APPLICATION": [900, 1900, 2900],
        "CNT_PAYMENT": [12, 24, 12],
    })
    result = aggregate_previous_loans(frame).set_index("SK_ID_CURR")
    assert result.loc[100, "PREV_APPLICATION_COUNT"] == 2
    assert result.loc[100, "PREV_REFUSAL_COUNT"] == 1
    assert result.loc[100, "PREV_REFUSAL_RATE"] == 0.5
    assert result.loc[200, "PREV_APPROVAL_COUNT"] == 1


def test_no_history_counts_are_zero_but_undefined_averages_stay_missing():
    app = pd.DataFrame({"SK_ID_CURR": [100, 200], "TARGET": [0, 1]})
    prev = pd.DataFrame({
        "SK_ID_PREV": [1],
        "SK_ID_CURR": [100],
        "NAME_CONTRACT_STATUS": ["Approved"],
        "AMT_CREDIT": [1000.0],
        "AMT_APPLICATION": [900.0],
        "CNT_PAYMENT": [12.0],
    })
    aggregated = aggregate_previous_loans(prev)
    joined = join_previous_features(app, aggregated).set_index("SK_ID_CURR")
    assert joined.loc[200, "PREV_APPLICATION_COUNT"] == 0
    assert joined.loc[200, "PREV_REFUSAL_COUNT"] == 0
    assert joined.loc[200, "HAS_PREVIOUS_APPLICATIONS"] == 0
    assert joined.loc[200, "HAS_PRIOR_REFUSAL"] == 0
    assert np.isnan(joined.loc[200, "PREV_AVG_CREDIT"])
    assert np.isnan(joined.loc[200, "PREV_REFUSAL_RATE"])