{{ config(materialized='view') }}

SELECT
    CloudProvider,
    CAST(ChargeDate AS DATE) AS ChargeDate,
    BusinessUnit,
    ServiceName,
    CAST(BilledCost AS DOUBLE) AS BilledCost

FROM read_parquet(
    '../data/processed/cloud_billing_with_business_unit.parquet'
)
