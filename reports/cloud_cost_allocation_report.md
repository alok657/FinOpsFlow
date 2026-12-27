
# Cloud Cost Allocation & Unit Economics Report

## 1. Project Overview

This report presents the cloud cost allocation and unit economics analysis for AWS and Azure billing data.

The objective is to understand cloud spending across business units and calculate cost efficiency using Daily Active Users (DAU) and API calls.

## 2. Dataset Overview

- AWS billing records: 100,000
- Azure billing records: 100,000
- Total billing records: 200,000
- Daily Active Users dataset: 1,440 records
- Business Units: Analytics, CustomerSuccess, Engineering, Product
- Plan Tiers: Premium and Standard
- Billing currency: USD

## 3. Methodology

### Business Unit Mapping

BusinessUnit metadata was retrieved from the original provider datasets:

- AWS: resource_tags_user_business_unit
- Azure: BusinessUnit

A separate enriched billing dataset was created without modifying the existing normalized datasets.

### Daily Active Users

DAU and API calls were aggregated by:

- ChargeDate
- BusinessUnit

Active users from Premium and Standard tiers were combined for business-unit-level calculations.

### Shared Cost Allocation

Shared infrastructure costs were allocated daily using the ActiveUsers ratio.

Allocation formula:

BU Allocation Share = BU ActiveUsers / Total ActiveUsers of all beneficiary BUs

Allocated Shared Cost = Daily Shared Cost × BU Allocation Share

### Unit Economics

Total Allocated Cost = Direct Cost + Allocated Shared Cost

Cost per Active User = Total Allocated Cost / Total Active Users

Cost per API Call = Total Allocated Cost / Total API Calls

### Premium User Analysis

Business-unit-level allocated costs were distributed between Premium and Standard users in proportion to their daily active-user counts.

This is a proportional allocation assumption, not direct tier-specific billing.

## 4. Business Unit Results

| Business Unit | Total Cloud Cost (USD) | Cost / Active User | Cost / API Call |
|---|---:|---:|---:|
| Analytics | 300,097.81 | 2.4127 | 0.036252 |
| CustomerSuccess | 445,156.64 | 2.5854 | 0.039905 |
| Engineering | 633,226.49 | 2.3778 | 0.035524 |
| Product | 483,284.28 | 2.2913 | 0.034201 |

## 5. Premium User Results

| Business Unit | Premium Users | Allocated Premium Cost (USD) | Cost / Premium User |
|---|---:|---:|---:|
| Analytics | 27,329 | 65,998.64 | 2.4150 |
| CustomerSuccess | 37,888 | 97,945.31 | 2.5851 |
| Engineering | 58,831 | 139,930.13 | 2.3785 |
| Product | 46,294 | 106,149.02 | 2.2929 |

## 6. Cost Reconciliation

| Metric | Amount (USD) |
|---|---:|
| Total Billing Cost | 1,861,765.23 |
| Direct Cost | 1,522,728.55 |
| Original Shared Cost | 339,036.67 |
| Allocated Shared Cost | 339,036.67 |
| Total Allocated Cost | 1,861,765.23 |
| Reconciliation Difference | 0.00 |

The original shared cost and allocated shared cost match exactly.

Direct cost plus allocated shared cost also matches the original billing cost.

## 7. Output Files

- data/processed/cloud_billing_with_business_unit.parquet
- data/processed/cloud_unit_economics.parquet
- src/cloud_cost_allocation.py
- src/validate_cost_allocation.py
- src/premium_user_analysis.py

## 8. Limitations

1. Billing cost calculations use the source net unblended cost for AWS and CostInBillingCurrency for Azure.
2. Cost allocation is based on daily ActiveUsers.
3. Premium and Standard tier costs are estimated proportionally using DAU.
4. Premium cost is not directly measured from tier-specific cloud billing.
5. Negative billing adjustments, credits, and refunds remain part of source billing costs.
6. Results are based on synthetic practice datasets and should not be interpreted as actual production cloud spending.

## 9. Conclusion

The analysis successfully allocated shared infrastructure costs across four business units using daily active-user ratios.

Cost per Active User and Cost per API Call were calculated for each business unit.

The cost reconciliation difference was zero, confirming that the total allocated cost matches the original billing cost under the selected cost definitions.

Premium-user cost estimates were also generated using proportional DAU allocation.
