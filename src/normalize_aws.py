
import duckdb

INPUT_FILE = "data/parquet/aws_billing.parquet"
OUTPUT_FILE = "data/processed/aws_focus.parquet"


def main():
    con = duckdb.connect()

    print("\n========== AWS FOCUS NORMALIZATION ==========")

    query = """
        COPY (
            SELECT
                CAST(bill_billing_period_start_date AS TIMESTAMP)
                    AS BillingPeriodStart,

                CAST(bill_billing_period_end_date AS TIMESTAMP)
                    AS BillingPeriodEnd,

                CAST(line_item_usage_start_date AS TIMESTAMP)
                    AS ChargePeriodStart,

                CAST(line_item_usage_end_date AS TIMESTAMP)
                    AS ChargePeriodEnd,

                -- Parent billing account unavailable
                CAST(NULL AS VARCHAR)
                    AS BillingAccountId,

                CAST(line_item_usage_account_id AS VARCHAR)
                    AS SubAccountId,

                product_product_name AS ServiceName,

                line_item_resource_id AS ResourceId,

                CAST(line_item_usage_amount AS DECIMAL(18,6))
                    AS ConsumedQuantity,

                pricing_unit AS ConsumedUnit,

                line_item_currency_code AS BillingCurrency,

                product_region AS RegionName,

                CAST(line_item_net_unblended_cost AS DECIMAL(18,6))
                    AS BilledCostCandidate,

                CAST(
                    CASE
                        WHEN line_item_line_item_type = 'DiscountedUsage'
                            THEN reservation_effective_cost

                        WHEN line_item_line_item_type = 'SavingsPlanCoveredUsage'
                            THEN savings_plan_savings_plan_effective_cost

                        ELSE line_item_net_unblended_cost
                    END
                    AS DECIMAL(18,6)
                ) AS EffectiveCostCandidate,

                -- Provisional synthetic-data classification
                CASE
                    WHEN line_item_line_item_type IN (
                        'Usage',
                        'DiscountedUsage',
                        'SavingsPlanCoveredUsage'
                    ) THEN 'Usage'

                    WHEN line_item_line_item_type = 'Tax'
                        THEN 'Tax'

                    WHEN line_item_line_item_type = 'Credit'
                        THEN 'Credit'

                    WHEN line_item_line_item_type IN (
                        'Fee',
                        'Discount'
                    ) THEN 'Adjustment'

                    ELSE NULL
                END AS ChargeCategoryCandidate,

                -- No correction evidence in source
                CAST(NULL AS VARCHAR)
                    AS ChargeClassCandidate,

                -- Proposed service grouping
                CASE
                    WHEN product_product_name IN (
                        'AmazonEC2',
                        'AmazonEKS',
                        'AWSLambda'
                    ) THEN 'Compute'

                    WHEN product_product_name IN (
                        'AmazonRDS',
                        'AmazonDynamoDB'
                    ) THEN 'Databases'

                    WHEN product_product_name = 'AmazonS3'
                        THEN 'Storage'

                    WHEN product_product_name = 'AmazonCloudFront'
                        THEN 'Web'

                    ELSE NULL
                END AS ServiceCategoryCandidate,

                line_item_line_item_type AS SourceChargeType,

                product_servicecode AS ProviderServiceCode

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

    print(f"Input records: 100000")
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

    print("\n--- SERVICE CATEGORY DISTRIBUTION ---")

    services = con.execute("""
        SELECT
            ServiceCategoryCandidate,
            COUNT(*) AS records

        FROM read_parquet(?)

        GROUP BY ServiceCategoryCandidate
        ORDER BY ServiceCategoryCandidate
    """, [OUTPUT_FILE]).fetchdf()

    print(services.to_string(index=False))

    print("\n--- NULL CHECK ---")

    nulls = con.execute("""
        SELECT
            COUNT(*) FILTER (
                WHERE BillingAccountId IS NULL
            ) AS missing_billing_account_id,

            COUNT(*) FILTER (
                WHERE ChargeCategoryCandidate IS NULL
            ) AS missing_charge_category,

            COUNT(*) FILTER (
                WHERE ServiceCategoryCandidate IS NULL
            ) AS missing_service_category

        FROM read_parquet(?)
    """, [OUTPUT_FILE]).fetchdf()

    print(nulls.to_string(index=False))

    print(f"\nOutput file: {OUTPUT_FILE}")

    print("\nIMPORTANT LIMITATIONS:")
    print("Fee and Discount use provisional Adjustment classification.")
    print("This synthetic assumption requires documentation.")
    print("BillingAccountId is unavailable in source data.")
    print("BilledCostCandidate is not invoice-validated.")
    print("EffectiveCostCandidate is not fully amortization-validated.")
    print("ChargeClassCandidate remains NULL.")
    print("This is an intermediate normalized dataset,")
    print("not a fully FOCUS-compliant dataset.")

    con.close()


if __name__ == "__main__":
    main()
