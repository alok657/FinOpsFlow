# FinOpsFlow – DuckDB Performance Report

## 1. Objective

To evaluate DuckDB query execution performance on AWS and Azure billing datasets stored in Parquet format.

The analysis focuses on record counting, service-wise cost aggregation, daily cost aggregation, account-wise cost aggregation, and cost validation.

## 2. Tools Used

- Python
- DuckDB
- Pandas
- Apache Parquet
- PyArrow

## 3. Dataset Information

| Dataset | Records | Columns |
|---|---:|---:|
| AWS | 100,000 | 29 |
| Azure | 100,000 | 30 |
| **Total** | **200,000** | |

Both datasets were processed and stored in Parquet format before analytical queries were executed.

## 4. Benchmarking Operations

The following operations were performed:

### AWS Billing Analysis
- Record count
- Service-wise cost aggregation
- Daily cost aggregation
- Account-wise cost aggregation

### Azure Billing Analysis
- Record count
- Service-wise cost aggregation
- Daily cost aggregation
- Account-wise cost aggregation

### Additional Checks
- Cost validation across all three aggregation methods.
- Missing and invalid cost value checks.
- Query execution time measurement.

## 5. Performance Results

Execution times were measured using Python's `time.perf_counter()`.

| Operation | AWS Time (seconds) | Azure Time (seconds) |
|---|---:|---:|
| Record Count | 1.2769 | 0.0029 |
| Service-wise Aggregation | 0.0237 | 0.0151 |
| Daily Aggregation | 0.0451 | 0.0172 |
| Account-wise Aggregation | 0.0135 | 0.0135 |

*Note: Execution times represent one benchmark run and may vary depending on system resources and query execution conditions.*

## 6. Cost Aggregation Results

### AWS

| Aggregation Method | Total Cost |
|---|---:|
| Service-wise | 948,063.62 |
| Daily | 948,063.62 |
| Account-wise | 948,063.62 |

### Azure

| Aggregation Method | Total Cost |
|---|---:|
| Service-wise | 956,056.26 |
| Daily | 956,056.26 |
| Account-wise | 956,056.26 |

## 7. Cost Validation

The total cost calculated through service-wise, daily, and account-wise aggregation was compared for both datasets.

| Validation Check | AWS | Azure |
|---|---|---|
| Maximum Difference | 0.000000 | 0.000000 |
| Validation Result | PASS | PASS |

All three aggregation methods produced matching totals for both AWS and Azure datasets.

Financial calculations were performed using DuckDB DECIMAL(18, 6) precision to avoid premature rounding during aggregation.

## 8. Data Quality Checks

| Data Quality Check | AWS | Azure |
|---|---:|---:|
| Missing Cost Values | 0 | 0 |
| Invalid Cost Values | 0 | 0 |

No missing or invalid cost values were detected in either dataset.

## 9. Conclusion

DuckDB successfully executed analytical queries directly on AWS and Azure Parquet datasets containing a combined total of 200,000 records.

The analysis successfully performed record counting, service-wise aggregation, daily aggregation, and account-wise aggregation.

Cost validation confirmed that the totals across all three aggregation methods matched for both datasets.

The benchmark also recorded query execution times and verified the quality of the cost data.

These results demonstrate successful analytical processing on the current datasets. Further benchmarking with larger datasets is required to evaluate scalability and performance under higher data volumes.