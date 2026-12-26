# FOCUS 1.0 - Final Normalization Gap Analysis

Generated: 2026-12-24T20:39:11

Scope: AWS and Azure normalized Parquet outputs.
This is a technical gap audit, not a certification of FOCUS compliance.

## 1. Official FOCUS 1.0 - 43 column availability

| FOCUS column | Feature level | Project field | AWS | Azure |
|---|---|---|---|---|
| AvailabilityZone | Recommended | RegionName | Present | Present |
| BilledCost | Mandatory | BilledCostCandidate | Present | Present |
| BillingAccountId | Mandatory | BillingAccountId | Present | Present |
| BillingAccountName | Mandatory | No mapping | Not mapped | Not mapped |
| BillingCurrency | Mandatory | BillingCurrency | Present | Present |
| BillingPeriodEnd | Mandatory | BillingPeriodEnd | Present | Present |
| BillingPeriodStart | Mandatory | BillingPeriodStart | Present | Present |
| ChargeCategory | Mandatory | ChargeCategoryCandidate | Present | Present |
| ChargeClass | Mandatory | ChargeClassCandidate | Present | Present |
| ChargeDescription | Mandatory-preview | SourceChargeType | Present | Present |
| ChargeFrequency | Recommended-preview | No mapping | Not mapped | Not mapped |
| ChargePeriodEnd | Mandatory | ChargePeriodEnd | Present | Present |
| ChargePeriodStart | Mandatory | ChargePeriodStart | Present | Present |
| CommitmentDiscountCategory | Conditional-preview | No mapping | Not mapped | Not mapped |
| CommitmentDiscountId | Conditional-preview | No mapping | Not mapped | Not mapped |
| CommitmentDiscountName | Conditional-preview | No mapping | Not mapped | Not mapped |
| CommitmentDiscountStatus | Conditional | No mapping | Not mapped | Not mapped |
| CommitmentDiscountType | Conditional-preview | No mapping | Not mapped | Not mapped |
| ConsumedQuantity | Conditional | ConsumedQuantity | Present | Present |
| ConsumedUnit | Conditional | ConsumedUnit | Present | Present |
| ContractedCost | Mandatory | No mapping | Not mapped | Not mapped |
| ContractedUnitPrice | Conditional | No mapping | Not mapped | Not mapped |
| EffectiveCost | Mandatory | EffectiveCostCandidate | Present | Present |
| InvoiceIssuer | Mandatory | No mapping | Not mapped | Not mapped |
| ListCost | Mandatory-preview | No mapping | Not mapped | Not mapped |
| ListUnitPrice | Conditional-preview | No mapping | Not mapped | Not mapped |
| PricingCategory | Conditional-preview | SourcePricingModel | Missing | Present |
| PricingQuantity | Mandatory-preview | ConsumedQuantity | Present | Present |
| PricingUnit | Mandatory-preview | ConsumedUnit | Present | Present |
| Provider | Mandatory | No mapping | Not mapped | Not mapped |
| Publisher | Mandatory | No mapping | Not mapped | Not mapped |
| RegionId | Conditional | No mapping | Not mapped | Not mapped |
| RegionName | Conditional | RegionName | Present | Present |
| ResourceId | Conditional | ResourceId | Present | Present |
| ResourceName | Conditional | No mapping | Not mapped | Not mapped |
| ResourceType | Conditional-preview | No mapping | Not mapped | Not mapped |
| ServiceCategory | Mandatory | ServiceCategoryCandidate | Present | Present |
| ServiceName | Mandatory | ServiceName | Present | Present |
| SkuId | Conditional-preview | No mapping | Not mapped | Not mapped |
| SkuPriceId | Conditional-preview | No mapping | Not mapped | Not mapped |
| SubAccountId | Conditional | SubAccountId | Present | Present |
| SubAccountName | Conditional | No mapping | Not mapped | Not mapped |
| Tags | Conditional-preview | No mapping | Not mapped | Not mapped |

Note: 'Present' means a project field has been mapped as a candidate. It does not prove semantic equivalence.

## 2. Mandatory field NULL checks

| FOCUS field | Project field | AWS NULL rows | Azure NULL rows |
|---|---|---:|---:|
| BilledCost | BilledCostCandidate | 0 | 0 |
| BillingAccountId | BillingAccountId | 100,000 | 0 |
| BillingCurrency | BillingCurrency | 0 | 0 |
| BillingPeriodEnd | BillingPeriodEnd | 0 | 0 |
| BillingPeriodStart | BillingPeriodStart | 0 | 0 |
| ChargeCategory | ChargeCategoryCandidate | 0 | 0 |
| ChargeClass | ChargeClassCandidate | 100,000 | 100,000 |
| ChargePeriodEnd | ChargePeriodEnd | 0 | 0 |
| ChargePeriodStart | ChargePeriodStart | 0 | 0 |
| EffectiveCost | EffectiveCostCandidate | 0 | 0 |
| PricingQuantity | ConsumedQuantity | 0 | 0 |
| PricingUnit | ConsumedUnit | 0 | 0 |
| ServiceCategory | ServiceCategoryCandidate | 0 | 0 |
| ServiceName | ServiceName | 0 | 0 |

Fields without a project mapping cannot be NULL-tested. They remain schema gaps.

## 3. Shared field data type comparison

| Project field | AWS type | Azure type | Result |
|---|---|---|---|
| BilledCostCandidate | DECIMAL(18,6) | DECIMAL(18,6) | MATCH |
| BillingAccountId | VARCHAR | VARCHAR | MATCH |
| BillingCurrency | VARCHAR | VARCHAR | MATCH |
| BillingPeriodEnd | TIMESTAMP | TIMESTAMP | MATCH |
| BillingPeriodStart | TIMESTAMP | TIMESTAMP | MATCH |
| ChargeCategoryCandidate | VARCHAR | VARCHAR | MATCH |
| ChargeClassCandidate | VARCHAR | VARCHAR | MATCH |
| ChargePeriodEnd | TIMESTAMP | TIMESTAMP | MATCH |
| ChargePeriodStart | TIMESTAMP | TIMESTAMP | MATCH |
| ConsumedQuantity | DECIMAL(18,6) | DECIMAL(18,6) | MATCH |
| ConsumedUnit | VARCHAR | VARCHAR | MATCH |
| EffectiveCostCandidate | DECIMAL(18,6) | DECIMAL(18,6) | MATCH |
| RegionName | VARCHAR | VARCHAR | MATCH |
| ResourceId | VARCHAR | VARCHAR | MATCH |
| ServiceCategoryCandidate | VARCHAR | VARCHAR | MATCH |
| ServiceName | VARCHAR | VARCHAR | MATCH |
| SourceChargeType | VARCHAR | VARCHAR | MATCH |
| SubAccountId | VARCHAR | VARCHAR | MATCH |

## 4. Category allowed-value checks

### AWS
- ChargeCategoryCandidate distinct values: ['Adjustment', 'Credit', 'Tax', 'Usage']
- Invalid values: None
- ServiceCategoryCandidate distinct values: ['Compute', 'Databases', 'Storage', 'Web']
- Invalid values: None

### Azure
- ChargeCategoryCandidate distinct values: ['Adjustment', 'Credit', 'Purchase', 'Usage']
- Invalid values: None
- ServiceCategoryCandidate distinct values: ['Compute', 'Containers', 'Databases', 'Networking', 'Serverless', 'Storage']
- Invalid values: ['Containers', 'Serverless']

## 5. ChargeClass review

- AWS: [(None, 100000)]
- Azure: [(None, 100000)]

FOCUS 1.0 ChargeClass can be NULL when a row is not a correction. A non-NULL value should be checked against correction semantics.

## 6. Cost metrics and charge-type review

### AWS
- BilledCostCandidate total: 905708.969750
- BilledCostCandidate NULL rows: 0
- EffectiveCostCandidate total: 905708.969750
- EffectiveCostCandidate NULL rows: 0
- ChargeCategory cost breakdown:
  - ('Adjustment', 4528, Decimal('-1624.417053'), Decimal('-1624.417053'))
  - ('Credit', 1988, Decimal('-721.225676'), Decimal('-721.225676'))
  - ('Tax', 1525, Decimal('772.793889'), Decimal('772.793889'))
  - ('Usage', 91959, Decimal('907281.818590'), Decimal('907281.818590'))

### Azure
- BilledCostCandidate total: 956056.258117
- BilledCostCandidate NULL rows: 0
- EffectiveCostCandidate total: 1016563.773610
- EffectiveCostCandidate NULL rows: 0
- ChargeCategory cost breakdown:
  - ('Adjustment', 1995, Decimal('-926.686528'), Decimal('20593.468626'))
  - ('Credit', 3501, Decimal('-3186.233377'), Decimal('35893.304161'))
  - ('Purchase', 3472, Decimal('30896.795590'), Decimal('36373.483354'))
  - ('Usage', 91032, Decimal('929272.382432'), Decimal('923703.517469'))

Cost totals alone do not prove EffectiveCost semantics. Purchase, Credit, Adjustment and Tax rows need source-specific interpretation.

## 7. AWS EC2 vs Azure Virtual Machines

### AWS EC2
- Matching records: 29,973
- BilledCostCandidate total: 371814.732957
- EffectiveCostCandidate total: 371814.732957
- Missing BillingAccountId: 29,973

### Azure Virtual Machines
- Matching records: 29,908
- BilledCostCandidate total: 392359.359859
- EffectiveCostCandidate total: 413311.223908
- Missing BillingAccountId: 0

## 8. Unified dataset integrity
- Unified fields: 22
- Unified rows: 200,000
- CloudProvider NULL rows: 0
- BillingPeriodStart NULL rows: 0
- BillingCurrency NULL rows: 0
- BilledCostCandidate NULL rows: 0
- ServiceCategoryCandidate NULL rows: 0

## 9. Audit conclusion

- Existing AWS, Azure and unified validation scripts passed their reported checks, except AWS BillingAccountId.
- This report checks availability and selected technical properties of all 43 FOCUS 1.0 columns.
- Candidate mappings require semantic validation; matching names or data types alone are insufficient.
- Missing mandatory fields are source/schema gaps and must not be filled with invented values.
- Synthetic billing data cannot establish reconciliation against actual provider invoices.
- Full FOCUS 1.0 conformance is NOT certified by this audit.

Recommended final status: Normalization audit completed with documented gaps, subject to review of category and cost-semantic findings above.