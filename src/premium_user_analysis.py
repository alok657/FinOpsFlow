import duckdb

con = duckdb.connect()

print("\n========== PREMIUM USER ECONOMICS ==========")

result = con.execute("""
WITH tier_dau AS (
    SELECT
        CAST(Date AS DATE) AS ChargeDate,
        BusinessUnit,
        PlanTier,
        SUM(ActiveUsers) AS ActiveUsers
    FROM read_csv_auto('data/business/daily_active_users.csv')
    GROUP BY 1, 2, 3
),
daily_cost AS (
    SELECT
        ChargeDate,
        BusinessUnit,
        TotalAllocatedCost
    FROM read_parquet('data/processed/cloud_unit_economics.parquet')
)
SELECT
    t.BusinessUnit,
    t.PlanTier,
    SUM(t.ActiveUsers) AS TotalActiveUsers,
    ROUND(SUM(
        c.TotalAllocatedCost * t.ActiveUsers /
        NULLIF(b.TotalUsers, 0)
    ), 2) AS AllocatedTierCost,
    ROUND(
        SUM(c.TotalAllocatedCost * t.ActiveUsers /
        NULLIF(b.TotalUsers, 0)) /
        NULLIF(SUM(t.ActiveUsers), 0), 4
    ) AS CostPerActiveUser
FROM tier_dau t
JOIN daily_cost c
    ON t.ChargeDate = c.ChargeDate
    AND t.BusinessUnit = c.BusinessUnit
JOIN (
    SELECT ChargeDate, BusinessUnit, SUM(ActiveUsers) AS TotalUsers
    FROM tier_dau
    GROUP BY 1, 2
) b
    ON t.ChargeDate = b.ChargeDate
    AND t.BusinessUnit = b.BusinessUnit
GROUP BY 1, 2
ORDER BY 1, 2
""").fetchdf()

print(result.to_string(index=False))

print("\nPremium users only:")
print(
    result[result["PlanTier"] == "Premium"].to_string(index=False)
)

con.close()
