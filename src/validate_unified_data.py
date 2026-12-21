
import duckdb

INPUT_FILE = "data/processed/unified_cloud_billing.parquet"


def main():
    con = duckdb.connect()

    print("\n========== UNIFIED DATA VALIDATION ==========")

    result = con.execute("""
        SELECT
            COUNT(*) AS total_records,

            COUNT(*) FILTER (
                WHERE CloudProvider = 'AWS'
            ) AS aws_records,

            COUNT(*) FILTER (
                WHERE CloudProvider = 'Azure'
            ) AS azure_records,

            COUNT(*) FILTER (
                WHERE CloudProvider IS NULL
            ) AS missing_provider,

            COUNT(*) FILTER (
                WHERE BillingPeriodStart IS NULL
            ) AS missing_billing_period,

            COUNT(*) FILTER (
                WHERE BillingCurrency IS NULL
            ) AS missing_currency,

            COUNT(*) FILTER (
                WHERE BilledCostCandidate IS NULL
            ) AS missing_billed_cost,

            COUNT(*) FILTER (
                WHERE ServiceCategoryCandidate IS NULL
            ) AS missing_service_category,

            SUM(BilledCostCandidate) AS total_billed_cost

        FROM read_parquet(?)
    """, [INPUT_FILE]).fetchdf()

    print("\n--- VALIDATION RESULTS ---")
    print(result.to_string(index=False))

    row = result.iloc[0]

    print("\n--- VALIDATION STATUS ---")

    print(
        "Total records:",
        "PASS" if row["total_records"] == 200000 else "FAIL"
    )

    print(
        "AWS records:",
        "PASS" if row["aws_records"] == 100000 else "FAIL"
    )

    print(
        "Azure records:",
        "PASS" if row["azure_records"] == 100000 else "FAIL"
    )

    print(
        "Provider identification:",
        "PASS" if row["missing_provider"] == 0 else "FAIL"
    )

    print(
        "Billing period:",
        "PASS" if row["missing_billing_period"] == 0 else "FAIL"
    )

    print(
        "Billing currency:",
        "PASS" if row["missing_currency"] == 0 else "FAIL"
    )

    print(
        "Billed cost:",
        "PASS" if row["missing_billed_cost"] == 0 else "FAIL"
    )

    print(
        "Service category:",
        "PASS" if row["missing_service_category"] == 0 else "FAIL"
    )

    print("\nNote: These checks do not establish full FOCUS compliance.")

    con.close()


if __name__ == "__main__":
    main()
