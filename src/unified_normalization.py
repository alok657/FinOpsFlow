
import duckdb

AWS_FILE = "data/processed/aws_focus.parquet"
AZURE_FILE = "data/processed/azure_focus.parquet"
OUTPUT_FILE = "data/processed/unified_cloud_billing.parquet"


def main():
    con = duckdb.connect()

    print("\n========== UNIFIED CLOUD BILLING PIPELINE ==========")

    query = """
        COPY (
            SELECT
                'AWS' AS CloudProvider,
                BillingPeriodStart,
                BillingPeriodEnd,
                ChargePeriodStart,
                ChargePeriodEnd,
                BillingAccountId,
                SubAccountId,
                ServiceName,
                ResourceId,
                ConsumedQuantity,
                ConsumedUnit,
                BillingCurrency,
                RegionName,
                BilledCostCandidate,
                EffectiveCostCandidate,
                ChargeCategoryCandidate,
                ChargeClassCandidate,
                ServiceCategoryCandidate,
                SourceChargeType,
                ProviderServiceCode,
                CAST(NULL AS VARCHAR) AS SourcePricingModel,
                CAST(NULL AS DOUBLE) AS SourceEffectivePrice
            FROM read_parquet(?)

            UNION ALL

            SELECT
                'Azure' AS CloudProvider,
                BillingPeriodStart,
                BillingPeriodEnd,
                ChargePeriodStart,
                ChargePeriodEnd,
                BillingAccountId,
                SubAccountId,
                ServiceName,
                ResourceId,
                ConsumedQuantity,
                ConsumedUnit,
                BillingCurrency,
                RegionName,
                BilledCostCandidate,
                EffectiveCostCandidate,
                ChargeCategoryCandidate,
                ChargeClassCandidate,
                ServiceCategoryCandidate,
                SourceChargeType,
                CAST(NULL AS VARCHAR) AS ProviderServiceCode,
                SourcePricingModel,
                SourceEffectivePrice
            FROM read_parquet(?)
        )
        TO ? (FORMAT PARQUET, COMPRESSION ZSTD)
    """

    con.execute(query, [AWS_FILE, AZURE_FILE, OUTPUT_FILE])

    print("\n--- RECORD COUNT ---")

    counts = con.execute("""
        SELECT
            CloudProvider,
            COUNT(*) AS records
        FROM read_parquet(?)
        GROUP BY CloudProvider
        ORDER BY CloudProvider
    """, [OUTPUT_FILE]).fetchdf()

    print(counts.to_string(index=False))

    total = con.execute("""
        SELECT COUNT(*)
        FROM read_parquet(?)
    """, [OUTPUT_FILE]).fetchone()[0]

    print(f"\nTotal unified records: {total}")

    print("\n--- CLOUD COST SUMMARY ---")

    costs = con.execute("""
        SELECT
            CloudProvider,
            SUM(BilledCostCandidate) AS billed_cost
        FROM read_parquet(?)
        GROUP BY CloudProvider
        ORDER BY CloudProvider
    """, [OUTPUT_FILE]).fetchdf()

    print(costs.to_string(index=False))

    print(f"\nOutput saved to: {OUTPUT_FILE}")

    print("\nIMPORTANT:")
    print("This is a unified intermediate billing dataset.")
    print("It is not yet claimed to be fully FOCUS-compliant.")

    con.close()


if __name__ == "__main__":
    main()
