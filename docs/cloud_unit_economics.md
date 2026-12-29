# Cloud Unit Economics and Shared Cost Allocation

## 1. Objective

This module calculates cloud cost at the Business Unit level by combining cloud billing data with Daily Active Users (DAU) and API call data.

The objective is to understand:
- Total cloud cost for each Business Unit.
- Direct cloud cost and allocated shared cost.
- Cost per Active User.
- Cost per API Call.

## 2. Input Datasets

The implementation uses:

- `data/processed/cloud_billing_with_business_unit.parquet`
- `data/business/daily_active_users.csv`

The billing dataset contains cloud provider, charge date, Business Unit, service name and billed cost.

The DAU dataset contains date, Business Unit, Plan Tier, Active Users, Total Sessions and API Calls.

## 3. Shared Cost Allocation Method

Direct costs are assigned to their respective Business Units.

Shared costs are distributed among the four beneficiary Business Units using their proportion of daily active users.

Formula:

Allocated Shared Cost =
Daily Shared Cost * (Business Unit Active Users / Total Daily Active Users)

Total Cloud Cost =
Direct Cost + Allocated Shared Cost

## 4. Unit Economics Calculations

Cost per Active User:

Total Cloud Cost / Total Active Users

Cost per API Call:

Total Cloud Cost / Total API Calls

Daily DAU and API calls are aggregated across Premium and Standard plan tiers for each Business Unit.

## 5. Premium and Standard Analysis

The Premium analysis distributes each Business Unit's daily allocated cloud cost between Premium and Standard users in proportion to their daily Active Users.

This is a proportional DAU-based allocation. It is not direct tier-specific cloud billing.

## 6. dbt Implementation

The following dbt models were added:

### Staging Models

- `stg_business_unit_billing.sql`
  - Reads the enriched cloud billing Parquet dataset.
  - Standardizes charge date and billed cost fields.

- `stg_daily_active_users.sql`
  - Reads the Daily Active Users CSV.
  - Standardizes activity date and numeric fields.

### Mart Model

- `business_unit_unit_economics.sql`
  - Aggregates daily active users and API calls.
  - Calculates direct costs.
  - Allocates shared costs using DAU proportions.
  - Calculates total cloud cost, cost per active user and cost per API call.

The mart is materialized as a table.

## 7. Business Unit Results

| Business Unit | Total Active Users | Total Cloud Cost (USD) | Cost per Active User (USD) | Cost per API Call (USD) |
|---|---:|---:|---:|---:|
| Analytics | 124385 | 300097.81 | 2.4127 | 0.036252 |
| CustomerSuccess | 172178 | 445156.64 | 2.5854 | 0.039905 |
| Engineering | 266308 | 633226.49 | 2.3778 | 0.035524 |
| Product | 210924 | 483284.28 | 2.2913 | 0.034201 |

## 8. Cost Reconciliation

The allocation was validated against the original billing cost.

- Total Billing Cost: USD 1,861,765.23
- Original Shared Cost: USD 339,036.67
- Direct Cost: USD 1,522,728.55
- Allocated Shared Cost: USD 339,036.67
- Total Allocated Cost: USD 1,861,765.23
- Reconciliation Difference: USD 0.00

This confirms that shared cost allocation preserves the total billing cost.

## 9. dbt Testing and Validation

The selected dbt models were executed successfully.

- Staging models: 2 successful.
- Unit economics mart: 1 successful.
- Selected data tests: 12 passed.
- Warnings: 0.
- Errors: 0.

Tests cover non-null fields and accepted Business Unit values.

## 10. Data and Methodology Notes

- The datasets used in this project are synthetic practice datasets, not actual AWS or Azure customer billing exports.
- Shared costs are allocated using daily Active User proportions.
- Premium and Standard costs are estimated through proportional DAU allocation.
- Cost per Active User and Cost per API Call are calculated from aggregated totals, not by averaging daily ratios.

## 11. Superset Dashboard

A Business Unit Unit Economics dashboard was created in Apache Superset using the `business_unit_unit_economics` dataset.

The dashboard contains the following visualizations:

1. Business Unit-wise Total Cloud Cost
   - Bar chart showing total cloud cost for each Business Unit.

2. Cost per Active User by Business Unit
   - Bar chart comparing the cost per active user across Business Units.

3. Cost per API Call by Business Unit
   - Table showing the cost per API call for each Business Unit.

Dashboard Name: `FinOpsFlow - Unit Economics Dashboard`

## 12. ClickHouse Data Validation

The unit economics data was validated in ClickHouse.

Validation results:

- Total records: 720
- Total Cloud Cost: USD 1,861,765.23
- Business Units: Analytics, CustomerSuccess, Engineering and Product.
- Each Business Unit contains 180 records.

Business Unit-wise cloud cost was compared between DuckDB and ClickHouse. The results matched.

This validation confirms that the unit economics records and aggregated cloud cost values are consistent across both databases.

