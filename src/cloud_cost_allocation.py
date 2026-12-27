
import duckdb
from pathlib import Path

con = duckdb.connect()

Path("data/processed").mkdir(parents=True, exist_ok=True)

print("\n========== CLOUD COST ALLOCATION ==========")

# 1. Prepare billing data with BusinessUnit
con.execute("""
COPY (
    SELECT
        'AWS' AS CloudProvider,
        CAST(line_item_usage_start_date AS DATE) AS ChargeDate,
        resource_tags_user_business_unit AS BusinessUnit,
        product_product_name AS ServiceName,
        CAST(line_item_net_unblended_cost AS DOUBLE) AS BilledCost
    FROM read_parquet('data/parquet/aws_billing.parquet')

    UNION ALL

    SELECT
        'Azure' AS CloudProvider,
        CAST(Date AS DATE) AS ChargeDate,
        BusinessUnit,
        ServiceName,
        CAST(CostInBillingCurrency AS DOUBLE) AS BilledCost
    FROM read_parquet('data/parquet/azure_billing.parquet')
)
TO 'data/processed/cloud_billing_with_business_unit.parquet'
(FORMAT PARQUET, COMPRESSION ZSTD)
""")

print("Billing data prepared.")

# 2. Aggregate daily active users and API calls
con.execute("""
CREATE OR REPLACE TEMP TABLE dau AS
SELECT
    CAST(Date AS DATE) AS ChargeDate,
    BusinessUnit,
    SUM(ActiveUsers) AS ActiveUsers,
    SUM(ApiCalls) AS ApiCalls
FROM read_csv_auto('data/business/daily_active_users.csv')
GROUP BY 1, 2
""")

# 3. Calculate direct costs
con.execute("""
CREATE OR REPLACE TEMP TABLE direct_cost AS
SELECT
    ChargeDate,
    BusinessUnit,
    SUM(BilledCost) AS DirectCost
FROM read_parquet(
    'data/processed/cloud_billing_with_business_unit.parquet'
)
WHERE BusinessUnit <> 'Shared'
GROUP BY 1, 2
""")

# 4. Calculate daily shared costs
con.execute("""
CREATE OR REPLACE TEMP TABLE shared_cost AS
SELECT
    ChargeDate,
    SUM(BilledCost) AS SharedCost
FROM read_parquet(
    'data/processed/cloud_billing_with_business_unit.parquet'
)
WHERE BusinessUnit = 'Shared'
GROUP BY 1
""")

# 5. Allocate shared costs based on DAU
con.execute("""
COPY (
    WITH daily_total AS (
        SELECT
            ChargeDate,
            SUM(ActiveUsers) AS TotalActiveUsers
        FROM dau
        GROUP BY ChargeDate
    )
    SELECT
        d.ChargeDate,
        d.BusinessUnit,
        d.ActiveUsers,
        d.ApiCalls,
        COALESCE(c.DirectCost, 0) AS DirectCost,
        COALESCE(s.SharedCost, 0) AS SharedCost,
        COALESCE(s.SharedCost, 0)
            * d.ActiveUsers / NULLIF(t.TotalActiveUsers, 0)
            AS AllocatedSharedCost,
        COALESCE(c.DirectCost, 0)
            + COALESCE(s.SharedCost, 0)
            * d.ActiveUsers / NULLIF(t.TotalActiveUsers, 0)
            AS TotalAllocatedCost
    FROM dau d
    LEFT JOIN direct_cost c
        ON d.ChargeDate = c.ChargeDate
        AND d.BusinessUnit = c.BusinessUnit
    LEFT JOIN shared_cost s
        ON d.ChargeDate = s.ChargeDate
    LEFT JOIN daily_total t
        ON d.ChargeDate = t.ChargeDate
)
TO 'data/processed/cloud_unit_economics.parquet'
(FORMAT PARQUET, COMPRESSION ZSTD)
""")

print("Shared cost allocation completed.")

# 6. Calculate unit economics summary
summary = con.execute("""
SELECT
    BusinessUnit,
    SUM(ActiveUsers) AS TotalActiveUsers,
    SUM(ApiCalls) AS TotalApiCalls,
    ROUND(SUM(DirectCost), 2) AS DirectCost,
    ROUND(SUM(AllocatedSharedCost), 2) AS AllocatedSharedCost,
    ROUND(SUM(TotalAllocatedCost), 2) AS TotalCloudCost,
    ROUND(
        SUM(TotalAllocatedCost) / NULLIF(SUM(ActiveUsers), 0), 4
    ) AS CostPerActiveUser,
    ROUND(
        SUM(TotalAllocatedCost) / NULLIF(SUM(ApiCalls), 0), 6
    ) AS CostPerApiCall
FROM read_parquet('data/processed/cloud_unit_economics.parquet')
GROUP BY BusinessUnit
ORDER BY BusinessUnit
""").fetchdf()

print("\n========== UNIT ECONOMICS SUMMARY ==========")
print(summary.to_string(index=False))

con.close()

print("\nOutput files created successfully.")
