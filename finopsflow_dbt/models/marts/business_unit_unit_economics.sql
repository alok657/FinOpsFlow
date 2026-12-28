{{ config(materialized='table') }}

WITH daily_dau AS (

    SELECT
        ActivityDate AS ChargeDate,
        BusinessUnit,
        SUM(ActiveUsers) AS TotalActiveUsers,
        SUM(ApiCalls) AS TotalApiCalls

    FROM {{ ref('stg_daily_active_users') }}

    GROUP BY
        ActivityDate,
        BusinessUnit

),

daily_total_dau AS (

    SELECT
        ChargeDate,
        SUM(TotalActiveUsers) AS TotalDailyActiveUsers

    FROM daily_dau

    GROUP BY ChargeDate

),

direct_cost AS (

    SELECT
        ChargeDate,
        BusinessUnit,
        SUM(BilledCost) AS DirectCost

    FROM {{ ref('stg_business_unit_billing') }}

    WHERE BusinessUnit != 'Shared'

    GROUP BY
        ChargeDate,
        BusinessUnit

),

shared_cost AS (

    SELECT
        ChargeDate,
        SUM(BilledCost) AS SharedCost

    FROM {{ ref('stg_business_unit_billing') }}

    WHERE BusinessUnit = 'Shared'

    GROUP BY ChargeDate

),

allocated_cost AS (

    SELECT
        dau.ChargeDate,
        dau.BusinessUnit,
        dau.TotalActiveUsers,
        dau.TotalApiCalls,

        COALESCE(dc.DirectCost, 0) AS DirectCost,

        COALESCE(sc.SharedCost, 0)
        * dau.TotalActiveUsers
        / NULLIF(td.TotalDailyActiveUsers, 0)
        AS AllocatedSharedCost

    FROM daily_dau dau

    JOIN daily_total_dau td
        ON dau.ChargeDate = td.ChargeDate

    LEFT JOIN direct_cost dc
        ON dau.ChargeDate = dc.ChargeDate
        AND dau.BusinessUnit = dc.BusinessUnit

    LEFT JOIN shared_cost sc
        ON dau.ChargeDate = sc.ChargeDate

)

SELECT
    ChargeDate,
    BusinessUnit,
    TotalActiveUsers,
    TotalApiCalls,
    DirectCost,
    AllocatedSharedCost,

    DirectCost + AllocatedSharedCost AS TotalCloudCost,

    (DirectCost + AllocatedSharedCost)
        / NULLIF(TotalActiveUsers, 0) AS CostPerActiveUser,

    (DirectCost + AllocatedSharedCost)
        / NULLIF(TotalApiCalls, 0) AS CostPerApiCall

FROM allocated_cost
