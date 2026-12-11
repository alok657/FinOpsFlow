# FinOpsFlow – Data Quality Report

## 1. Project Overview
This report documents the data cleaning and quality validation
performed on AWS and Azure billing datasets.

## 2. Dataset Information

| Dataset | Original Records | Final Records |
|---|---:|---:|
| AWS | 100,000 | 100,000 |
| Azure | 100,000 | 100,000 |

## 3. Data Cleaning Operations

### AWS
- Missing product instance types were handled using:
  - Not Specified for AmazonEC2 records.
  - Not Applicable for other records.
- Missing reservation ARN values were replaced with Not Applicable.
- Missing Savings Plan ARN values were replaced with Not Applicable.

### Azure
- Missing ReservationId values were replaced with Not Applicable.
- Missing BenefitId values were replaced with Not Applicable.

- Duplicate records were removed where present.

## 4. Data Quality Results

| Quality Check | AWS | Azure |
|---|---:|---:|
| Total Records | 100,000 | 100,000 |
| Missing Values | 0 | 0 |
| Duplicate Rows | 0 | 0 |

## 5. Output Files

- data/processed/aws_cur_style_synthetic_100k_cleaned.csv
- data/processed/azure_cost_management_style_synthetic_100k_cleaned.csv

## 6. Conclusion

Both datasets were successfully processed and validated.
No missing values or duplicate rows remain in the
processed datasets.

The cleaned datasets are ready for the next stage
of the FinOpsFlow project.