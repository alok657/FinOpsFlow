
{{ config(materialized='view') }}

SELECT
    CloudProvider,
    BillingPeriodStart,
    BillingPeriodEnd,
    ChargePeriodStart,
    ChargePeriodEnd,
    BillingAccountId,
    SubAccountId,
    ServiceName,
    ResourceId,
    ConsumedQuantity,
    ConsumedUnit,
    BillingCurrency,
    RegionName,
    BilledCostCandidate,
    EffectiveCostCandidate,
    ChargeCategoryCandidate,
    ChargeClassCandidate,
    ServiceCategoryCandidate,
    SourceChargeType,
    ProviderServiceCode,
    SourcePricingModel,
    SourceEffectivePrice

FROM read_parquet(
    '../data/processed/unified_cloud_billing.parquet'
)
