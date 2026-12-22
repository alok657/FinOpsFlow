
{{ config(materialized='table') }}

SELECT
    CloudProvider,
    BillingAccountId,
    SubAccountId,
    BillingCurrency,

    COUNT(*) AS TotalRecords,

    SUM(BilledCostCandidate) AS TotalBilledCost,

    SUM(EffectiveCostCandidate) AS TotalEffectiveCostCandidate

FROM {{ ref('stg_cloud_billing') }}

GROUP BY
    CloudProvider,
    BillingAccountId,
    SubAccountId,
    BillingCurrency

ORDER BY
    CloudProvider,
    BillingAccountId,
    SubAccountId
