import duckdb

con = duckdb.connect()

print("\n--- SOURCE BILLING COST ---")
print(con.execute("""
SELECT
    ROUND(SUM(BilledCost), 2) AS TotalBillingCost,
    ROUND(SUM(BilledCost) FILTER (
        WHERE BusinessUnit = 'Shared'
    ), 2) AS OriginalSharedCost
FROM read_parquet(
    'data/processed/cloud_billing_with_business_unit.parquet'
)
""").fetchdf().to_string(index=False))

print("\n--- ALLOCATION RECONCILIATION ---")
print(con.execute("""
SELECT
    ROUND(SUM(DirectCost), 2) AS DirectCost,
    ROUND(SUM(AllocatedSharedCost), 2) AS AllocatedSharedCost,
    ROUND(SUM(TotalAllocatedCost), 2) AS TotalAllocatedCost
FROM read_parquet(
    'data/processed/cloud_unit_economics.parquet'
)
""").fetchdf().to_string(index=False))

con.close()
