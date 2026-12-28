{{ config(materialized='view') }}

SELECT
    CAST(Date AS DATE) AS ActivityDate,
    BusinessUnit,
    PlanTier,
    CAST(ActiveUsers AS BIGINT) AS ActiveUsers,
    CAST(TotalSessions AS BIGINT) AS TotalSessions,
    CAST(ApiCalls AS BIGINT) AS ApiCalls

FROM read_csv_auto(
    '../data/business/daily_active_users.csv',
    header = true
)
