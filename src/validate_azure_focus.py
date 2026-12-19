
import duckdb

SOURCE_FILE = "data/parquet/azure_billing.parquet"
OUTPUT_FILE = "data/processed/azure_focus.parquet"


def main():
    con = duckdb.connect()

    print("\n========== AZURE NORMALIZATION VALIDATION ==========")

    result = con.execute("""
        SELECT
            (SELECT COUNT(*)
             FROM read_parquet(?)) AS source_records,

            (SELECT COUNT(*)
             FROM read_parquet(?)) AS output_records,

            (SELECT COUNT(*) FILTER (
                WHERE BillingAccountId IS NULL
             )
             FROM read_parquet(?)) AS missing_billing_account,

            (SELECT COUNT(*) FILTER (
                WHERE SubAccountId IS NULL
             )
             FROM read_parquet(?)) AS missing_subscription,

            (SELECT COUNT(*) FILTER (
                WHERE ChargeCategoryCandidate IS NULL
             )
             FROM read_parquet(?)) AS missing_charge_category,

            (SELECT COUNT(*) FILTER (
                WHERE ServiceCategoryCandidate IS NULL
             )
             FROM read_parquet(?)) AS missing_service_category,

            (SELECT SUM(CostInBillingCurrency)
             FROM read_parquet(?)) AS source_billed_cost,

            (SELECT SUM(BilledCostCandidate)
             FROM read_parquet(?)) AS output_billed_cost
    """, [
        SOURCE_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        SOURCE_FILE,
        OUTPUT_FILE
    ]).fetchdf()

    print("\n--- VALIDATION RESULTS ---")
    print(result.to_string(index=False))

    row = result.iloc[0]

    print("\n--- VALIDATION STATUS ---")

    print(
        "Record count:",
        "PASS" if row["source_records"] == row["output_records"] else "FAIL"
    )

    print(
        "BillingAccountId:",
        "PASS" if row["missing_billing_account"] == 0 else "FAIL"
    )

    print(
        "SubAccountId:",
        "PASS" if row["missing_subscription"] == 0 else "FAIL"
    )

    print(
        "ChargeCategory:",
        "PASS" if row["missing_charge_category"] == 0 else "FAIL"
    )

    print(
        "ServiceCategory:",
        "PASS" if row["missing_service_category"] == 0 else "FAIL"
    )

    cost_difference = abs(
        row["source_billed_cost"] - row["output_billed_cost"]
    )

    print(
        "Billed cost reconciliation:",
        "PASS" if cost_difference < 0.000001 else "FAIL"
    )

    print("\nNote: Passing these checks does not establish full FOCUS compliance.")

    con.close()


if __name__ == "__main__":
    main()
