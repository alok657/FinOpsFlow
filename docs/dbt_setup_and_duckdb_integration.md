# dbt Setup and DuckDB Integration

## Objective
To integrate dbt with DuckDB and prepare the unified cloud billing data for further analytics.

## Environment
- Python: 3.12.10
- dbt Core: 1.12.8
- dbt DuckDB Adapter: 1.12.0

## Implementation

The following tasks were completed:

- Installed dbt-duckdb.
- Created the FinOpsFlow dbt project.
- Configured the DuckDB connection.
- Verified the connection using `dbt debug`.
- Configured the unified billing Parquet file as input.
- Created the staging model `stg_cloud_billing`.
- Successfully executed the model using `dbt run`.
- Previewed the staging data using `dbt show`.

## Data Verification

| Cloud Provider | Records | Billed Cost |
|---|---:|---:|
| AWS | 100,000 | 905,708.969750 |
| Azure | 100,000 | 956,056.258117 |
| Total | 200,000 | 1,861,765.227867 |

## Result

The dbt staging model successfully reads the unified AWS and Azure billing dataset through DuckDB.

The staging model is ready for downstream analytical models.

## Limitation

The staging model uses intermediate normalized billing fields. Successful dbt execution does not establish full FOCUS compliance.