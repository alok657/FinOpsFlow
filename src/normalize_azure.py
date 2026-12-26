
import duckdb

INPUT_FILE = "data/parquet/azure_billing.parquet"
OUTPUT_FILE = "data/processed/azure_focus.parquet"


def main():
    con = duckdb.connect()

    print("\n========== AZURE FOCUS NORMALIZATION ==========")

    query = """
        COPY (
            SELECT
                CAST(BillingPeriodStartDate AS TIMESTAMP)
                    AS BillingPeriodStart,

                CAST(BillingPeriodEndDate AS TIMESTAMP)
                    AS BillingPeriodEnd,

                CAST(Date AS TIMESTAMP)
                    AS ChargePeriodStart,

                CAST(Date AS TIMESTAMP)
                    AS ChargePeriodEnd,

                BillingAccountId,

                SubscriptionId AS SubAccountId,

                ServiceName,

                ResourceId,

                CAST(Quantity AS DECIMAL(18,6))
                    AS ConsumedQuantity,

                UnitOfMeasure AS ConsumedUnit,

                BillingCurrency,

                ResourceLocation AS RegionName,

                CAST(CostInBillingCurrency AS DECIMAL(18,6))
                    AS BilledCostCandidate,

                CAST(
                    Quantity * EffectivePrice
                    AS DECIMAL(18,6)
                ) AS EffectiveCostCandidate,

                CASE
                    WHEN ChargeType = 'Usage'
                        THEN 'Usage'

                    WHEN ChargeType = 'Purchase'
                        THEN 'Purchase'

                    WHEN ChargeType = 'Credit'
                        THEN 'Credit'

                    WHEN ChargeType = 'Refund'
                        THEN 'Adjustment'

                    ELSE NULL
                END AS ChargeCategoryCandidate,

                CAST(NULL AS VARCHAR)
                    AS ChargeClassCandidate,

                CASE
                    WHEN MeterCategory IN ('Containers', 'Serverless')
                        THEN 'Compute'
                    ELSE MeterCategory 
                END AS ServiceCategoryCandidate,

                ChargeType AS SourceChargeType,

                PricingModel AS SourcePricingModel,

                EffectivePrice AS SourceEffectivePrice

            FROM read_parquet(?)
        )
        TO ? (FORMAT PARQUET, COMPRESSION ZSTD)
    """

    con.execute(query, [INPUT_FILE, OUTPUT_FILE])

    print("\n--- RECORD COUNT ---")

    count = con.execute("""
        SELECT COUNT(*)
        FROM read_parquet(?)
    """, [OUTPUT_FILE]).fetchone()[0]

    print(f"Output records: {count}")

    print("\n--- CHARGE CATEGORY DISTRIBUTION ---")

    categories = con.execute("""
        SELECT
            ChargeCategoryCandidate,
            COUNT(*) AS records
        FROM read_parquet(?)
        GROUP BY ChargeCategoryCandidate
        ORDER BY ChargeCategoryCandidate
    """, [OUTPUT_FILE]).fetchdf()

    print(categories.to_string(index=False))

    print("\n--- NULL CHECK ---")

    nulls = con.execute("""
        SELECT
            COUNT(*) FILTER (
                WHERE BillingAccountId IS NULL
            ) AS missing_billing_account,

            COUNT(*) FILTER (
                WHERE SubAccountId IS NULL
            ) AS missing_subscription,

            COUNT(*) FILTER (
                WHERE ChargeCategoryCandidate IS NULL
            ) AS missing_charge_category,

            COUNT(*) FILTER (
                WHERE ServiceCategoryCandidate IS NULL
            ) AS missing_service_category

        FROM read_parquet(?)
    """, [OUTPUT_FILE]).fetchdf()

    print(nulls.to_string(index=False))

    print("\n--- COST RECONCILIATION ---")

    costs = con.execute("""
        SELECT
            SUM(BilledCostCandidate) AS billed_cost_total,
            SUM(EffectiveCostCandidate) AS effective_cost_candidate_total
        FROM read_parquet(?)
    """, [OUTPUT_FILE]).fetchdf()

    print(costs.to_string(index=False))

    print("\nIMPORTANT:")
    print("EffectiveCostCandidate is a provisional calculation.")
    print("It is not yet validated against FOCUS cost semantics.")
    print("Charge category mapping requires source validation.")

    print(f"\nOutput saved to: {OUTPUT_FILE}")

    con.close()


if __name__ == "__main__":
    main()
