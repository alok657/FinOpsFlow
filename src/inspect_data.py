
import pandas as pd

# AWS and Azure dataset paths
aws_file = "data/processed/aws_cur_style_synthetic_100k_cleaned.csv"
azure_file = "data/processed/azure_cost_management_style_synthetic_100k_cleaned.csv"

# Read CSV files
aws_data = pd.read_csv(aws_file)
azure_data = pd.read_csv(azure_file)

# Display AWS information
print("\n========== AWS DATASET ==========")
print("Rows and Columns:", aws_data.shape)
print("\nColumn Names:")
print(aws_data.columns.tolist())
print("\nFirst 5 Rows:")
print(aws_data.head())

# Display Azure information
print("\n========== AZURE DATASET ==========")
print("Rows and Columns:", azure_data.shape)
print("\nColumn Names:")
print(azure_data.columns.tolist())
print("\nFirst 5 Rows:")
print(azure_data.head())

print("\n========== DATASET ROW COUNT ==========")
print("AWS Total Rows:", len(aws_data))
print("Azure Total Rows:", len(azure_data))


# ========== DATA QUALITY CHECK ==========

def check_data_quality(data, dataset_name):
    print(f"\n========== {dataset_name} DATA QUALITY ==========")

    # Check missing values
    missing_values = data.isnull().sum()
    print("\nMissing Values:")
    print(missing_values[missing_values > 0])

    # Check duplicate rows
    duplicate_count = data.duplicated().sum()
    print("\nDuplicate Rows:", duplicate_count)

    # Check total records
    print("Total Records:", len(data))


check_data_quality(aws_data, "AWS")
check_data_quality(azure_data, "AZURE")
