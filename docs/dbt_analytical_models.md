# dbt Cloud Cost Analytical Models

## Objective

To develop analytical models using dbt and DuckDB for analyzing unified AWS and Azure cloud billing data.

## Models Implemented

### 1. Daily Cloud Cost Model
Model: `daily_cloud_cost`

- Groups billing records by charge date, cloud provider and billing currency.
- Calculates total records and billed cost.
- Calculates EffectiveCostCandidate separately.

### 2. Account-wise Cloud Cost Model
Model: `account_cloud_cost`

- Groups records by cloud provider, billing account, sub-account and currency.
- Calculates account-wise billed cost.
- Preserves missing AWS BillingAccountId values as NULL.

### 3. ServiceCategory-wise Cloud Cost Model
Model: `service_category_cloud_cost`

- Groups billing records by cloud provider and service category.
- Calculates total records and billed cost for each category.

## Execution Results

| Model | Output Records | Status |
|---|---:|---|
| Daily Cloud Cost | 360 | PASS |
| Account Cloud Cost | 6 | PASS |
| Service Category Cloud Cost | 10 | PASS |

## Conclusion

All three analytical models were successfully executed using dbt and DuckDB. The models provide daily, account-wise and service category-wise cloud cost summaries for the unified billing dataset.

Note: EffectiveCostCandidate is an intermediate candidate field and has not been fully validated against FOCUS EffectiveCost requirements.