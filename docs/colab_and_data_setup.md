# Google Colab and data setup

## Source data

The assignment ZIP contains the three original CSV files:

- `credit_risk_applicants.csv`
- `credit_risk_previous_loans.csv`
- `credit_risk_metadata.csv`

Keep the CSVs together in a folder named `data/raw`. The source files are intentionally not committed to GitHub because the combined extracted data is approximately 571 MB. Upload the original ZIP or extracted CSVs to the shared Google Drive submission folder.

## Run in Google Colab

1. Upload `notebooks/consumer_lending_risk_analysis.ipynb` to Colab.
2. Upload and extract `Resourse.zip` into `MyDrive/ConsumerLending/data/raw/` so the three CSVs sit directly inside `raw/`.
3. In the notebook's first code cell, uncomment the Google Drive mount lines and set `DATA_DIR` to `/content/drive/MyDrive/ConsumerLending/data/raw`.
4. Set `OUTPUT_DIR` to `/content/drive/MyDrive/ConsumerLending/outputs` if you want exports retained in Drive.
5. Run all cells from top to bottom. The notebook uses the supplied data dictionary and never overwrites the source CSVs.

## Run locally

From the repository root, install `requirements.txt` and run the notebook. The default path is `data/raw` and outputs are saved under `outputs/`.

## Important scope note

The industry-benchmark test is not estimable from the supplied resources because no industry benchmark or aligned peer dataset is provided. Do not substitute an invented rate.