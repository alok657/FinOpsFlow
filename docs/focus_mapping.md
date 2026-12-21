# FinOpsFlow – FOCUS 1.0 Mapping Documentation

## 1. Objective

The objective of this document is to analyze AWS and Azure cloud billing datasets and identify mappings to the FinOps Open Cost and Usage Specification (FOCUS) 1.0 standard.

The project aims to create a unified billing data structure that supports:
- Multi-cloud cost analysis.
- Standardized billing data.
- Service-wise cost comparison.
- Usage and resource analysis.
- Cloud cost optimization.

This document records the initial mapping analysis, data inspection findings, normalization progress, validation results, and known limitations.

## 2. Source Dataset Information

| Dataset | Records | Columns |
|---|---:|---:|
| AWS | 100,000 | 29 |
| Azure | 100,000 | 30 |
| Total | 200,000 | 59 |

Both datasets are synthetic billing datasets created for project development and testing.

**Important:** These datasets are not direct exports from live AWS or Azure billing accounts.

## 3. Tools and Technologies Used

- Python 3.12
- DuckDB
- Pandas
- PyArrow
- Apache Parquet
- SQL
- FOCUS 1.0 Specification

## 4. Initial FOCUS Column Mapping

The following table identifies candidate mappings between the source datasets and FOCUS columns.

| FOCUS Field | AWS Source Column | Azure Source Column | Mapping Status |
|---|---|---|---|
| BillingPeriodStart | bill_billing_period_start_date | BillingPeriodStartDate | Candidate |
| BillingPeriodEnd | bill_billing_period_end_date | BillingPeriodEndDate | Candidate |
| ChargePeriodStart | line_item_usage_start_date | Date | Needs validation |
| ChargePeriodEnd | line_item_usage_end_date | Not directly available | Pending |
| BillingAccountId | Not available | BillingAccountId | AWS source missing |
| SubAccountId | line_item_usage_account_id | SubscriptionId | Candidate |
| ServiceName | product_product_name | ServiceName | Candidate |
| ResourceId | line_item_resource_id | ResourceId | Candidate |
| ConsumedQuantity | line_item_usage_amount | Quantity | Candidate |
| ConsumedUnit | pricing_unit | UnitOfMeasure | Candidate |
| BillingCurrency | line_item_currency_code | BillingCurrency | Candidate |
| RegionName | product_region | ResourceLocation | Needs validation |
| BilledCost | line_item_net_unblended_cost | CostInBillingCurrency | Needs validation |
| EffectiveCost | Reservation and Savings Plan effective cost fields | Requires calculation rules | Needs validation |
| ChargeCategory | Derived from line-item type and charge meaning | Derived from ChargeType | Pending |
| ChargeClass | Requires correction-period information | Requires correction-period information | Pending |
| ServiceCategory | Derived from service classification | Derived from service classification | Pending |

**Note:** These are source-to-FOCUS mapping candidates, not all verified final mappings. Provider-specific semantics and the official FOCUS definitions must be considered before final implementation.

## 5. AWS Cost-Related Field Analysis

The following cost-related source fields were identified:

- line_item_unblended_cost
- line_item_net_unblended_cost
- reservation_effective_cost
- savings_plan_savings_plan_effective_cost
- line_item_currency_code
- line_item_line_item_type

### 5.1 AWS Cost Field Comparison

| Charge Type | Records | Unblended Cost | Net Unblended Cost |
|---|---:|---:|---:|
| Credit | 1,988 | -721.225676 | -721.225676 |
| Discount | 2,526 | -1,931.378459 | -1,931.378459 |
| DiscountedUsage | 6,021 | 62,207.424803 | 48,493.902688 |
| Fee | 2,002 | 306.961406 | 306.961406 |
| SavingsPlanCoveredUsage | 8,095 | 82,770.970279 | 66,239.058988 |
| Tax | 1,525 | 772.793889 | 772.793889 |
| Usage | 77,843 | 804,658.070751 | 792,548.856914 |

### 5.2 Cost Mapping Findings

The source field line_item_net_unblended_cost was selected as an intermediate BilledCostCandidate.

Reservation and Savings Plan effective cost fields were inspected separately.

However:
- BilledCostCandidate has not been reconciled against an actual invoice.
- EffectiveCostCandidate is an intermediate calculation.
- Commitment purchase fees and amortization treatment require further validation.
- The current candidate values must not be presented as final FOCUS cost values.

## 6. Azure Cost-Related Field Analysis

The following Azure source fields were identified:

- CostInBillingCurrency
- EffectivePrice
- PayGPrice
- BillingCurrency
- ChargeType
- PricingModel
- Quantity

The inspected Azure dataset contains four charge types:

| Charge Type | Records | Total Cost |
|---|---:|---:|
| Usage | 91,032 | 929,272.382432 |
| Purchase | 3,472 | 30,896.795590 |
| Credit | 3,501 | -3,186.233377 |
| Refund | 1,995 | -926.686528 |

### Azure Pricing Models

| Pricing Model | Records |
|---|---:|
| OnDemand | 78,243 |
| Reservation | 12,796 |
| SavingsPlan | 8,961 |

Negative cost values are present in Credit and Refund records. These must be classified according to their billing meaning rather than simply their numerical sign.

Azure normalization is pending.

## 7. AWS Initial Data Inspection

### 7.1 Dataset Structure

The AWS Parquet dataset contains 100,000 records and 29 source columns.

The source columns were inspected using DuckDB.

### 7.2 Account Analysis

Source field:
- line_item_usage_account_id

Findings:
- Total records: 100,000
- Distinct usage accounts: 3

The usage account ID is a candidate for FOCUS SubAccountId.

BillingAccountId is not directly available in the inspected source columns.

The account hierarchy cannot be established from the usage account ID alone.

### 7.3 Date Field Analysis

Source fields:

- bill_billing_period_start_date
- bill_billing_period_end_date
- line_item_usage_start_date
- line_item_usage_end_date

Observed ranges:

| Field | Minimum | Maximum |
|---|---|---|
| Billing period start | 2026-06-01 | 2026-12-01 |
| Billing period end | 2026-07-01 | 2027-01-01 |
| Usage start | 2026-06-15 00:01 | 2026-12-11 23:53 |
| Usage end | 2026-06-15 01:30 | 2026-12-12 03:38 |

The source contains both date and time information in its usage timestamps.

Preliminary mapping:

- BillingPeriodStart → bill_billing_period_start_date
- BillingPeriodEnd → bill_billing_period_end_date
- ChargePeriodStart → line_item_usage_start_date
- ChargePeriodEnd → line_item_usage_end_date

Date formats and boundary semantics must be validated during final normalization.

## 8. AWS Dimension Field Analysis

### 8.1 Billing Currency

Source: line_item_currency_code

| Currency | Records |
|---|---:|
| USD | 100,000 |

Preliminary mapping: BillingCurrency.

### 8.2 Region

Source: product_region

| Region | Records |
|---|---:|
| Europe (Ireland) | 25,168 |
| Asia Pacific (Mumbai) | 25,035 |
| US East (N. Virginia) | 24,992 |
| Asia Pacific (Singapore) | 24,805 |

Preliminary mapping: RegionName.

### 8.3 Pricing Units

Source: pricing_unit

| Pricing Unit | Records |
|---|---:|
| Hrs | 54,073 |
| GB-Mo | 18,101 |
| Requests | 17,782 |
| GB | 10,044 |

Preliminary mapping: ConsumedUnit.

Source units should be preserved or converted only according to the FOCUS unit-format requirements.

### 8.4 Consumed Quantity

Source: line_item_usage_amount

- Total records: 100,000
- Non-null records: 100,000
- Minimum: -0.0
- Maximum: 239.994

Preliminary mapping: ConsumedQuantity.

## 9. AWS Service Analysis

The AWS dataset contains seven distinct services.

| AWS Service | Service Code | Records | Net Cost |
|---|---|---:|---:|
| AmazonEC2 | AmazonEC2 | 29,973 | 371,814.732957 |
| AmazonS3 | AmazonS3 | 18,101 | 46,047.381764 |
| AmazonRDS | AmazonRDS | 14,047 | 286,127.832384 |
| AmazonEKS | AmazonEKS | 10,053 | 113,132.781505 |
| AmazonCloudFront | AmazonCloudFront | 10,044 | 87,746.220711 |
| AmazonDynamoDB | AmazonDynamoDB | 9,855 | 822.412474 |
| AWSLambda | AWSLambda | 7,927 | 17.607955 |

## 10. AWS ServiceCategory Mapping

The following are proposed classifications based on the primary function of each service and the allowed FOCUS 1.0 ServiceCategory values.

| AWS Service | Proposed FOCUS ServiceCategory |
|---|---|
| AmazonEC2 | Compute |
| AmazonS3 | Storage |
| AmazonRDS | Databases |
| AmazonEKS | Compute |
| AmazonCloudFront | Web |
| AmazonDynamoDB | Databases |
| AWSLambda | Compute |

These mappings follow the FOCUS 1.0 category vocabulary.

Final classifications should be reviewed against provider-specific service descriptions.

## 11. AWS ChargeCategory Analysis

FOCUS 1.0 defines the following allowed ChargeCategory values:

- Usage
- Purchase
- Tax
- Credit
- Adjustment

The preliminary AWS mapping is:

| AWS Source Type | Proposed FOCUS ChargeCategory | Status |
|---|---|---|
| Usage | Usage | Candidate |
| DiscountedUsage | Usage | Candidate |
| SavingsPlanCoveredUsage | Usage | Candidate |
| Credit | Credit | Candidate |
| Tax | Tax | Candidate |
| Discount | Pending classification | Pending |
| Fee | Pending classification | Pending |

### Mapping Notes

- Usage represents charges for consumed resources.
- DiscountedUsage represents discounted resource consumption.
- SavingsPlanCoveredUsage represents resource consumption covered by a Savings Plan.
- Credit is a candidate for provider-granted credits.
- Tax is a candidate for applicable taxes.
- Discount requires further investigation to determine whether it represents an adjustment or another charge type.
- Fee requires investigation of its underlying billing meaning before assigning a category.

Negative values alone must not determine ChargeCategory.

The final classification must be based on the economic nature of the charge.

## 12. AWS ChargeClass Mapping Rules

FOCUS ChargeClass indicates whether a row represents a correction to one or more charges invoiced in a previous billing period.

Rules:

- Use Correction when a charge corrects a previously invoiced billing period.
- Use null when the charge is not such a correction.
- A credit, discount, refund, or negative amount does not automatically mean Correction.

The synthetic AWS dataset does not currently provide sufficient evidence to identify previous-period corrections.

Therefore, ChargeClass mapping requires additional validation.

## 13. AWS FOCUS Mapping Limitations

The inspected synthetic AWS dataset does not directly contain:

- BillingAccountId
- BillingAccountName
- Invoice Issuer
- Explicit previous-period correction indicators
- Complete commitment purchase and amortization information

The field line_item_usage_account_id is a candidate for SubAccountId, not BillingAccountId.

Missing mandatory FOCUS fields must not be populated using invented or unsupported values.

The current AWS output is an intermediate normalized dataset, not a fully FOCUS-compliant dataset.

## 14. AWS Normalization Implementation

### 14.1 Normalization Script

File:
- src/normalize_aws.py

The script reads the AWS Parquet dataset and creates an intermediate normalized output.

### 14.2 Output Dataset

Output file:

data/processed/aws_focus.parquet

### 14.3 Current Output Fields

The intermediate dataset contains:

- BillingPeriodStart
- BillingPeriodEnd
- ChargePeriodStart
- ChargePeriodEnd
- SubAccountId
- ServiceName
- ResourceId
- ConsumedQuantity
- ConsumedUnit
- BillingCurrency
- RegionName
- BilledCostCandidate
- EffectiveCostCandidate
- SourceChargeType
- ProviderServiceCode

The candidate cost fields are retained for further validation.

Final FOCUS columns, including BillingAccountId and ChargeCategory, still require implementation and validation.

## 15. AWS Normalization Validation Results

### 15.1 Record Count Validation

| Metric | Result |
|---|---:|
| Source records | 100,000 |
| Output records | 100,000 |

The input and output record counts match.

### 15.2 Missing Value Validation

| Field | Missing Records |
|---|---:|
| ServiceName | 0 |
| BillingCurrency | 0 |
| BilledCostCandidate | 0 |
| EffectiveCostCandidate | 0 |

### 15.3 Currency Validation

| Currency | Records |
|---|---:|
| USD | 100,000 |

### 15.4 Cost Reconciliation

| Metric | Amount |
|---|---:|
| Source net unblended cost | 905,708.969750 |
| Output BilledCostCandidate | 905,708.969750 |
| Output EffectiveCostCandidate | 905,708.969750 |

The record count and BilledCostCandidate total match the source dataset.

However, this is a source-to-output reconciliation, not invoice reconciliation.

### 15.5 Effective Cost Limitation

Reservation effective cost:
- DiscountedUsage records: 6,021
- Reservation effective cost: 48,493.902688

Savings Plan effective cost:
- SavingsPlanCoveredUsage records: 8,095
- Savings Plan effective cost: 66,239.058988

The current EffectiveCostCandidate calculation is not yet validated against the full FOCUS amortization requirements.

Commitment fees and amortization treatment require further investigation.

## 16. Project Progress and Remaining Tasks

| Task | Status |
|---|---|
| AWS dataset inspection | Completed |
| Azure dataset inspection | Completed |
| Initial FOCUS column mapping | Completed |
| AWS cost field analysis | Completed |
| AWS account analysis | Completed |
| AWS date analysis | Completed |
| AWS dimension analysis | Completed |
| AWS service analysis | Completed |
| Initial AWS ServiceCategory mapping | Proposed |
| AWS ChargeCategory mapping | In progress |
| AWS ChargeClass mapping | Pending |
| Final BilledCost calculation | Pending |
| Final EffectiveCost calculation | Pending |
| AWS normalized dataset | Intermediate output generated |
| Final FOCUS compliance validation | Pending |
| Azure FOCUS normalization | Pending |
| Unified AWS and Azure dataset | Pending |
| dbt integration and models | Pending |

## 17. Conclusion

The initial AWS and Azure billing datasets have been inspected and analyzed.

An intermediate AWS normalization pipeline has been implemented using Python and DuckDB.

The generated output contains 100,000 records, and initial record-count, missing-value, currency, and cost reconciliation checks have been completed successfully.

Further work is required to finalize mandatory FOCUS fields, validate cost semantics, classify charges, and establish complete provider-specific mappings.

The project will proceed with final AWS normalization, Azure normalization, unified FOCUS data generation, and dbt-based analytical models.

## 18. Official References

1. FOCUS 1.0 Specification – Columns:
   https://focus.finops.org/docs/specification/v1-0/columns/

2. FOCUS 1.0 – ChargeCategory:
   https://focus.finops.org/docs/specification/v1-0/columns/cost-and-usage/charge-category/

3. FOCUS 1.0 – ChargeClass:
   https://focus.finops.org/docs/specification/v1-0/columns/charge-class/

4. FOCUS 1.0 – ServiceCategory:
   https://focus.finops.org/docs/specification/v1-0/columns/cost-and-usage/service-category/

5. FOCUS 1.0 – EffectiveCost:
   https://focus.finops.org/docs/specification/v1-0/columns/effective-cost/

6. AWS Data Exports – FOCUS 1.0 with AWS columns:
   https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-focus-1-0-aws-columns.html

**Documentation Status:** Initial mapping and AWS intermediate normalization documented. Final FOCUS compliance remains pending.

### AWS Fee and Discount Investigation

**Investigation Results**

The AWS dataset contains:
- Discount: 2,526 records
- Fee: 2,002 records

Both charge types have zero usage quantity and no valid Reservation ARN or Savings Plan ARN values.

**Discount findings:**
- Total net cost: -1,931.378459 USD
- Negative cost values across all seven AWS services.
- The dataset does not provide sufficient business context to identify the exact discount reason.

**Fee findings:**
- Total net cost: 306.961406 USD
- Positive cost values across all seven AWS services.
- No valid commitment identifiers are available to establish whether these charges represent commitment purchases.

**FOCUS Mapping Decision**

Fee and Discount will remain under investigation. Their final FOCUS ChargeCategory values will not be assigned using cost sign or source charge type alone.

Additional source documentation or billing context is required before final classification.

This limitation will be considered during FOCUS normalization and validation.

## AWS Normalization – Day 2 Results

### Normalization Output
- Source records: 100,000
- Normalized records: 100,000
- Output: `data/processed/aws_focus.parquet`

### ChargeCategory Distribution

| ChargeCategory | Records |
|---|---:|
| Usage | 91,959 |
| Adjustment | 4,528 |
| Credit | 1,988 |
| Tax | 1,525 |

Fee and Discount records are provisionally mapped to Adjustment as a documented synthetic-data assumption. This classification is not independently verified against actual AWS billing semantics.

### ServiceCategory Distribution

| ServiceCategory | Records |
|---|---:|
| Compute | 47,953 |
| Databases | 23,902 |
| Storage | 18,101 |
| Web | 10,044 |

These are proposed service groupings and require final taxonomy review.

### Validation Results
- Record count validation: PASS
- ChargeCategory null check: PASS
- ServiceCategory null check: PASS
- Cost reconciliation: PASS
- BillingAccountId validation: PENDING

Source net cost and BilledCostCandidate both total 905,708.96975 USD.

### Known Limitations
1. BillingAccountId is unavailable in the synthetic source dataset.
2. BilledCostCandidate has not been validated against an invoice.
3. EffectiveCostCandidate has not been fully validated for commitment amortization.
4. ChargeClass remains NULL because correction evidence is unavailable.
5. Fee and Discount classification is provisional.

This output is an intermediate normalized dataset and is not claimed to be fully FOCUS-compliant.


## Azure Normalization – Week 2 Day 3

### Normalization Summary

- Source dataset: Azure billing synthetic dataset
- Input records: 100,000
- Normalized output: data/processed/azure_focus.parquet
- Output records: 100,000

### Field Mapping

- BillingPeriodStartDate -> BillingPeriodStart
- BillingPeriodEndDate -> BillingPeriodEnd
- Date -> ChargePeriodStart and ChargePeriodEnd
- BillingAccountId -> BillingAccountId
- SubscriptionId -> SubAccountId
- ServiceName -> ServiceName
- ResourceId -> ResourceId
- Quantity -> ConsumedQuantity
- UnitOfMeasure -> ConsumedUnit
- CostInBillingCurrency -> BilledCostCandidate
- ResourceLocation -> RegionName
- MeterCategory -> ServiceCategoryCandidate

### Charge Category Distribution

- Usage: 91,032
- Credit: 3,501
- Purchase: 3,472
- Adjustment: 1,995

### Validation Results

- Source records: 100,000
- Output records: 100,000
- Missing BillingAccountId: 0
- Missing SubAccountId: 0
- Missing ChargeCategory: 0
- Missing ServiceCategory: 0
- Billed cost reconciliation: PASS

### Known Limitations

- EffectiveCostCandidate is calculated using Quantity multiplied by EffectivePrice and is not validated against FOCUS EffectiveCost semantics.
- 8,233 source records did not match the Quantity × EffectivePrice formula within the tested tolerance.
- Charge category mapping is provisional and requires semantic verification.
- Successful validation does not establish full FOCUS compliance.


## Unified Cloud Billing Schema – Week 2 Day 4

### Objective
Combine normalized AWS and Azure billing datasets into one common structure.

### Input Files
- data/processed/aws_focus.parquet
- data/processed/azure_focus.parquet

### Output File
- data/processed/unified_cloud_billing.parquet

### Unified Dataset Summary
- AWS records: 100,000
- Azure records: 100,000
- Total records: 200,000
- AWS billed cost: 905,708.969750 USD
- Azure billed cost: 956,056.258117 USD
- Combined billed cost: 1,861,765.227867 USD

### Schema Integration
- Added CloudProvider column.
- Standardized common column names and data types.
- Preserved provider-specific source fields.
- Used UNION ALL to combine both datasets.

### Validation Results
- Total record count: PASS
- AWS record count: PASS
- Azure record count: PASS
- Provider identification: PASS
- Billing period: PASS
- Billing currency: PASS
- Billed cost: PASS
- Service category: PASS

### Known Limitations
- This is a unified intermediate billing dataset.
- Full FOCUS compliance has not yet been established.
- EffectiveCostCandidate and charge category semantics require further validation.

