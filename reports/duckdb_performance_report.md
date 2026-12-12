
# FinOpsFlow – DuckDB Performance Report

## 1. Objective
To evaluate DuckDB query execution performance on AWS and Azure billing datasets stored in Parquet format.

## 2. Tools Used
- Python
- DuckDB
- Pandas
- Apache Parquet

## 3. Dataset Information

| Dataset | Records | Columns |
|---|---:|---:|
| AWS | 100,000 | 29 |
| Azure | 100,000 | 30 |

## 4. Benchmarking Operations

The following operations were benchmarked:

- AWS record count query
- Azure record count query
- AWS service-wise cost aggregation
- Azure service-wise cost aggregation

## 5. Performance Results

Execution timings are measured using Python's time.perf_counter().

Actual query execution times are available in the terminal output.

## 6. Conclusion

DuckDB successfully executed analytical queries directly on AWS and Azure Parquet files.

Record counting and service-wise cost aggregation were completed successfully.

The benchmark provides an initial performance measurement for the current datasets and system environment.

Further testing with larger datasets can be performed to evaluate scalability.
