# FinOpsFlow – Cloud Cost Intelligence Engine

A Python-based cloud cost analytics project designed to process AWS and Azure billing datasets, convert them into Parquet format, and perform analytical queries using DuckDB.

## Project Overview

FinOpsFlow focuses on cloud billing data ingestion, data cleaning, storage optimization, and cost analysis.

The project processes AWS CUR-style and Azure Cost Management-style datasets and performs analytical operations to understand cloud spending patterns.

## Objectives

- Ingest AWS and Azure billing datasets.
- Inspect and clean billing data.
- Handle missing and duplicate values.
- Convert cleaned CSV files into Parquet format.
- Use DuckDB for analytical query execution.
- Perform service-wise, daily, and account-wise cost aggregation.
- Validate cost aggregation results.
- Measure query execution performance.

## Technologies Used

- Python 3.12
- Pandas
- DuckDB
- PyArrow
- Apache Parquet
- Git and GitHub
- Visual Studio Code

## Dataset Information

The project currently uses synthetic AWS CUR-style and Azure Cost Management-style datasets.

| Dataset | Records | Columns |
|---|---:|---:|
| AWS | 100,000 | 29 |
| Azure | 100,000 | 30 |
| Total | 200,000 | |

These datasets are used for development and analytical testing. They are not live billing exports from AWS or Azure.

## Project Structure

```text
FinOpsFlow/
│
├── data/
│   ├── raw/
│   │   ├── aws/
│   │   └── azure/
│   ├── processed/
│   └── parquet/
│
├── notebooks/
│
├── reports/
│   ├── data_quality_report.md
│   ├── parquet_conversion_report.md
│   ├── duckdb_performance_report.md
│   └── repeated_benchmark_results.csv
│
├── src/
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── convert_to_parquet.py
│   ├── duckdb_analysis.py
│   └── benchmark_queries.py
│
├── .gitignore
├── main.py
└── README.md
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/alok657/FinOpsFlow.git
cd FinOpsFlow
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```bash
venv\Scripts\Activate.ps1
```

### 4. Install Required Libraries

```bash
pip install pandas duckdb pyarrow
```

## Execution Steps

Run the following scripts from the project root directory.

### 1. Inspect Billing Data

```bash
python src/inspect_data.py
```

### 2. Clean Billing Data

```bash
python src/clean_data.py
```

### 3. Convert CSV Files to Parquet

```bash
python src/convert_to_parquet.py
```

### 4. Perform DuckDB Analysis

```bash
python src/duckdb_analysis.py
```

### 5. Run Repeated Query Benchmark

```bash
python src/benchmark_queries.py
```

**Note:** The raw and processed datasets must be placed in their respective directories before running the scripts.

## Analytical Operations

The project performs the following operations:

- AWS and Azure record counting.
- Service-wise cloud cost aggregation.
- Daily cloud cost aggregation.
- Account-wise cloud cost aggregation.
- Cost validation across aggregation methods.
- Missing and invalid cost value checks.
- Repeated query performance benchmarking.

## Current Results

- AWS dataset: 100,000 records.
- Azure dataset: 100,000 records.
- Combined dataset: 200,000 records.
- AWS aggregated cost: 948,063.62.
- Azure aggregated cost: 956,056.26.
- Cost validation: PASS for both datasets.
- Missing and invalid cost values: 0 in both datasets.

## Reports

Detailed project reports are available in the `reports/` directory:

- `data_quality_report.md` – Data inspection and cleaning results.
- `parquet_conversion_report.md` – CSV to Parquet conversion results.
- `duckdb_performance_report.md` – DuckDB analytical operations and performance results.
- `repeated_benchmark_results.csv` – Repeated query benchmark measurements.

## Current Project Status

The initial billing ingestion, data cleaning, Parquet conversion, DuckDB analytical processing, and repeated benchmarking work has been completed using the current synthetic datasets.

Further development will focus on cloud cost data normalization and additional analytical capabilities.

## Author

FinOpsFlow – Cloud Cost Intelligence Engine