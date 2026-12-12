
# FinOpsFlow – Parquet Conversion Report

## 1. Objective
Convert cleaned AWS and Azure billing CSV datasets into Parquet format for efficient analytical processing.

## 2. Tools Used
- Python
- Pandas
- PyArrow

## 3. Conversion Results

| Dataset | Rows | Columns | CSV Size | Parquet Size |
|---|---:|---:|---:|---:|
| AWS | 100,000 | 29 | 38.93 MB | 6.90 MB |
| Azure | 100,000 | 30 | 54.46 MB | 5.83 MB |

## 4. Storage Reduction

- AWS: Approximately 82.3%
- Azure: Approximately 89.3%

## 5. Validation
- Both Parquet files were successfully read.
- AWS records: 100,000
- Azure records: 100,000
- Missing values: 0 in both datasets.

## 6. Conclusion
Both cleaned billing datasets were successfully converted into Parquet format.

The converted files are ready for the next stage of the FinOpsFlow project: analytical processing using DuckDB.
