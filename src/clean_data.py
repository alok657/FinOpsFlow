
import pandas as pd
from pathlib import Path

# Project directories
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_aws(data):
    # AWS optional billing fields
    column = "product_instance_type"

    if column in data.columns:
        if "product_product_name" in data.columns:
            is_ec2 = data["product_product_name"].eq("AmazonEC2")

            data.loc[
                data[column].isna() & is_ec2, column
            ] = "Not Specified"

            data.loc[
                data[column].isna() & ~is_ec2, column
            ] = "Not Applicable"

    for column in [
        "reservation_reservation_a_r_n",
        "savings_plan_savings_plan_a_r_n"
    ]:
        if column in data.columns:
            data[column] = data[column].fillna("Not Applicable")

    return data


def clean_azure(data):
    # Azure optional benefit identifiers
    for column in ["ReservationId", "BenefitId"]:
        if column in data.columns:
            data[column] = data[column].fillna("Not Applicable")

    return data


def process_dataset(input_path, output_path, dataset_name):

    print(f"\nProcessing {dataset_name}...")

    data = pd.read_csv(input_path)

    original_rows = len(data)

    if dataset_name == "AWS":
        data = clean_aws(data)
    elif dataset_name == "AZURE":
        data = clean_azure(data)

    # Remove duplicate records
    data = data.drop_duplicates()

    # Save processed dataset
    data.to_csv(output_path, index=False)

    print("Original rows:", original_rows)
    print("Final rows:", len(data))
    print("Missing values:", data.isnull().sum().sum())
    print("Duplicate rows:", data.duplicated().sum())
    print("Saved:", output_path)


# AWS processing
process_dataset(
    RAW_DIR / "aws" / "aws_cur_style_synthetic_100k.csv",
    PROCESSED_DIR / "aws_cur_style_synthetic_100k_cleaned.csv",
    "AWS"
)

# Azure processing
process_dataset(
    RAW_DIR / "azure" / "azure_cost_management_style_synthetic_100k.csv",
    PROCESSED_DIR / "azure_cost_management_style_synthetic_100k_cleaned.csv",
    "AZURE"
)
