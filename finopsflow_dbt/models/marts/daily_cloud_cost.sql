
{{ config(materialized='table') }}

SELECT
    CAST(ChargePeriodStart AS DATE) AS ChargeDate,
    CloudProvider,
    BillingCurrency,

    COUNT(*) AS TotalRecords,

    SUM(BilledCostCandidate) AS TotalBilledCost,

    SUM(EffectiveCostCandidate) AS TotalEffectiveCostCandidate

FROM {{ ref('stg_cloud_billing') }}

GROUP BY
    CAST(ChargePeriodStart AS DATE),
    CloudProvider,
    BillingCurrency

ORDER BY
    ChargeDate,
    CloudProvider
