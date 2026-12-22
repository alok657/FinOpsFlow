# dbt Testing and Validation

## Objective

To validate the dbt analytical models and verify the consistency of cloud billing cost aggregations.

## Testing Performed

The following validations were performed:

1. Executed `dbt test` to run configured data quality tests.
2. Executed `dbt run` to verify all dbt models.
3. Executed `dbt build` to build models and run tests together.
4. Checked important columns for NULL values.
5. Validated CloudProvider values against AWS and Azure.
6. Compared billed cost totals across all analytical models.

## Cost Reconciliation Results

| Model | Total Billed Cost |
|---|---:|
| Daily | 1,861,765.228 |
| Account | 1,861,765.228 |
| Service Category | 1,861,765.228 |

All three aggregated totals matched.

## Result

The configured dbt tests completed successfully, and the analytical models produced consistent billed cost totals.

No cost difference was observed between the three aggregation levels.

## Limitations

- AWS BillingAccountId is unavailable in the source dataset and remains NULL.
- EffectiveCostCandidate is not yet fully validated against FOCUS EffectiveCost requirements.
- The project uses synthetic AWS and Azure billing datasets.

## Conclusion

The dbt analytical models passed the configured testing and cost reconciliation checks. The analytical layer is ready for further development and refinement.