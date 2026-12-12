import pandas as pd
from pathlib import Path

PROCESSED_DIR = Path("data/processed")
PARQUET_DIR = Path("data/parquet")

PARQUET_DIR.mkdir(parents=True, exist_ok=True)


def convert_csv_to_parquet(input_file, output_file, dataset_name):
    print(f"\nConverting {dataset_name} to Parquet...")

    data = pd.read_csv(input_file)

    data.to_parquet(output_file, engine="pyarrow", index=False)

    print("Rows:", len(data))
    print("Columns:", len(data.columns))
    print("Saved:", output_file)


# AWS conversion
convert_csv_to_parquet(
    PROCESSED_DIR / "aws_cur_style_synthetic_100k_cleaned.csv",
    PARQUET_DIR / "aws_billing.parquet",
    "AWS"
)

# Azure conversion
convert_csv_to_parquet(
    PROCESSED_DIR / "azure_cost_management_style_synthetic_100k_cleaned.csv",
    PARQUET_DIR / "azure_billing.parquet",
    "AZURE"
)