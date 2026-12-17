# FinOpsFlow – FOCUS 1.0 Mapping Documentation

## 1. Objective

The objective of this document is to identify and map AWS and Azure billing dataset columns to the FinOps Open Cost and Usage Specification (FOCUS) 1.0 standard.

This mapping will help create a unified billing data structure for cloud cost analysis.

## 2. Source Dataset Information

| Dataset | Records | Columns |
|---|---:|---:|
| AWS | 100,000 | 29 |
| Azure | 100,000 | 30 |
| Total | 200,000 | 59 |

Both datasets are synthetic billing datasets used for project development and testing.

## 3. Tools Used

- Python 3.12
- DuckDB
- Pandas
- PyArrow
- Apache Parquet
- FOCUS 1.0 Specification

## 4. Initial FOCUS Column Mapping

The following table identifies possible source columns for the common FOCUS fields.

| FOCUS Field | AWS Source Column | Azure Source Column | Mapping Status |
|---|---|---|---|
| BillingPeriodStart | bill_billing_period_start_date | BillingPeriodStartDate | Direct candidate |
| BillingPeriodEnd | bill_billing_period_end_date | BillingPeriodEndDate | Direct candidate |
| ChargePeriodStart | line_item_usage_start_date | Date | Needs validation |
| ChargePeriodEnd | line_item_usage_end_date | Not directly available | Pending |
| BillingAccountId | Not directly available | BillingAccountId | Pending AWS mapping |
| SubAccountId | line_item_usage_account_id | SubscriptionId | Needs validation |
| ServiceName | product_product_name | ServiceName | Direct candidate |
| ResourceId | line_item_resource_id | ResourceId | Direct candidate |
| ConsumedQuantity | line_item_usage_amount | Quantity | Direct candidate |
| ConsumedUnit | pricing_unit | UnitOfMeasure | Direct candidate |
| BillingCurrency | line_item_currency_code | BillingCurrency | Direct candidate |
| RegionName | product_region | ResourceLocation | Needs validation |
| BilledCost | Cost fields require verification | CostInBillingCurrency | Needs validation |
| EffectiveCost | Reservation and Savings Plan cost fields | Cost fields require verification | Needs calculation rules |
| ServiceCategory | Requires classification | Requires classification | Pending |

## 5. AWS Cost-Related Fields

The following AWS source columns were identified:

- line_item_unblended_cost
- line_item_net_unblended_cost
- reservation_effective_cost
- savings_plan_savings_plan_effective_cost
- line_item_currency_code
- line_item_line_item_type

These fields have different billing meanings. Their appropriate FOCUS cost mappings will be determined after validating charge types and cost calculation rules.

## 6. Azure Cost-Related Fields

The following Azure source columns were identified:

- CostInBillingCurrency
- EffectivePrice
- PayGPrice
- BillingCurrency
- ChargeType
- PricingModel
- Quantity

The sample data contains both Usage and Credit charge types. Negative cost values are also present and must be handled correctly during normalization.

## 7. Initial Observations

1. AWS and Azure use different column names for similar billing concepts.
2. Both datasets contain service, resource, usage, billing period, and cost information.
3. AWS has multiple cost-related fields for different billing scenarios.
4. Azure provides charge type and pricing model information.
5. Some FOCUS fields require transformation or additional source information rather than direct column mapping.

## 8. Pending Mapping Tasks

- Validate AWS BillingAccountId and SubAccountId mapping.
- Determine the correct ChargeCategory and ChargeClass transformation rules.
- Establish BilledCost and EffectiveCost calculation rules.
- Identify ServiceCategory classification rules.
- Validate date and numeric data types.
- Identify missing mandatory FOCUS fields and suitable handling rules.

## 9. Reference

FOCUS 1.0 Official Specification:

https://focus.finops.org/docs/specification/v1-0/columns/

This document represents the initial mapping analysis. Final mappings will be validated against the official FOCUS 1.0 definitions before implementing the normalization pipeline.

## Charge Type Analysis

### AWS Line Item Types
The AWS dataset contains seven line item types:
Usage, DiscountedUsage, SavingsPlanCoveredUsage,
Credit, Discount, Fee, and Tax.

Negative cost values are present for Credit and Discount.
These charge types require separate classification during
FOCUS normalization.

### Azure Charge Types
The Azure dataset contains four charge types:
Usage, Purchase, Credit, and Refund.

Negative cost values are present for Credit and Refund.
These charge types require separate classification during
FOCUS normalization.

### Azure Pricing Models
The dataset contains three pricing models:
OnDemand, Reservation, and SavingsPlan.

### Pending Mapping Decisions
- Validate AWS and Azure charge type mapping to FOCUS ChargeCategory.
- Determine whether additional fields are needed for ChargeClass.
- Validate BilledCost and EffectiveCost calculations.
- Preserve negative credits, discounts, and refunds correctly.