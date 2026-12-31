
import duckdb
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

input_file = PROJECT_ROOT / "data" / "processed" / "unified_cloud_billing.parquet"
output_file = PROJECT_ROOT / "data" / "processed" / "daily_cloud_spend.csv"

con = duckdb.connect()

query = f"""
SELECT
    CloudProvider,
    CAST(ChargePeriodStart AS DATE) AS usage_date,
    ROUND(SUM(EffectiveCostCandidate), 2) AS daily_cloud_cost,
    COUNT(DISTINCT ResourceId) AS resource_count
FROM read_parquet('{input_file.as_posix()}')
GROUP BY
    CloudProvider,
    CAST(ChargePeriodStart AS DATE)
ORDER BY
    usage_date,
    CloudProvider
"""

result = con.execute(query).fetchdf()
result.to_csv(output_file, index=False)

print("Daily cloud spending dataset created successfully!")
print("Total records:", len(result))
print("Saved at:", output_file)

con.close()
