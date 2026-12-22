
{{ config(materialized='table') }}

SELECT
    CloudProvider,
    ServiceCategoryCandidate,
    BillingCurrency,

    COUNT(*) AS TotalRecords,

    SUM(BilledCostCandidate) AS TotalBilledCost,

    SUM(EffectiveCostCandidate) AS TotalEffectiveCostCandidate

FROM {{ ref('stg_cloud_billing') }}

GROUP BY
    CloudProvider,
    ServiceCategoryCandidate,
    BillingCurrency

ORDER BY
    CloudProvider,
    ServiceCategoryCandidate
