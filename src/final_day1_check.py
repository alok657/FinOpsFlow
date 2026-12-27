import duckdb
from pathlib import Path

con = duckdb.connect()

print("\n========== FINAL DAY 1 VALIDATION ==========")

billing = con.execute("""
SELECT
    COUNT(*) AS records,
    COUNT(*) FILTER (WHERE BusinessUnit IS NULL) AS missing_business_unit,
    COUNT(DISTINCT ChargeDate) AS billing_days
FROM read_parquet(
    'data/processed/cloud_billing_with_business_unit.parquet'
)
""").fetchdf()

print("\nBilling dataset:")
print(billing.to_string(index=False))

economics = con.execute("""
SELECT
    COUNT(*) AS records,
    COUNT(DISTINCT BusinessUnit) AS business_units,
    COUNT(*) FILTER (WHERE ActiveUsers IS NULL OR ActiveUsers = 0)
        AS invalid_dau
FROM read_parquet(
    'data/processed/cloud_unit_economics.parquet'
)
""").fetchdf()

print("\nUnit economics dataset:")
print(economics.to_string(index=False))

print("\nRequired files:")
for file in [
    'src/cloud_cost_allocation.py',
    'src/validate_cost_allocation.py',
    'src/premium_user_analysis.py',
    'reports/cloud_cost_allocation_report.md',
    'data/processed/cloud_billing_with_business_unit.parquet',
    'data/processed/cloud_unit_economics.parquet'
]:
    print(f"{file}: {'OK' if Path(file).exists() else 'MISSING'}")

con.close()
