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

## 10. Repeated Query Benchmark

To obtain more consistent performance measurements, all eight analytical queries were executed five times each.

One warm-up execution was performed before measurement and excluded from the reported results.

### Benchmark Results

| Query | Average (sec) | Median (sec) | Minimum (sec) | Maximum (sec) |
|---|---:|---:|---:|---:|
| AWS Record Count | 0.0021 | 0.0019 | 0.0017 | 0.0025 |
| Azure Record Count | 0.0020 | 0.0019 | 0.0018 | 0.0022 |
| AWS Service Aggregation | 0.0102 | 0.0103 | 0.0096 | 0.0106 |
| Azure Service Aggregation | 0.0110 | 0.0112 | 0.0101 | 0.0117 |
| AWS Daily Aggregation | 0.0280 | 0.0280 | 0.0264 | 0.0297 |
| Azure Daily Aggregation | 0.0133 | 0.0134 | 0.0127 | 0.0137 |
| AWS Account Aggregation | 0.0086 | 0.0089 | 0.0077 | 0.0096 |
| Azure Account Aggregation | 0.0086 | 0.0085 | 0.0084 | 0.0088 |

### Benchmark Methodology

- Each query was executed five times for measurement.
- One warm-up execution was excluded from the measurements.
- Average, median, minimum, and maximum execution times were calculated.
- Results were exported to `reports/repeated_benchmark_results.csv`.

### Conclusion

Repeated benchmarking provided multiple execution-time measurements for all eight analytical queries.

The results show consistent execution times across the five measured runs under the current system and warm-cache conditions.

Further testing with larger datasets and cold-cache conditions is required to evaluate scalability and performance under different workloads.