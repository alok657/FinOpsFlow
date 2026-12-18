
import duckdb

SOURCE_FILE = "data/parquet/aws_billing.parquet"
OUTPUT_FILE = "data/processed/aws_focus.parquet"


def main():
    con = duckdb.connect()

    print("\n========== FINAL AWS NORMALIZATION VALIDATION ==========")

    result = con.execute("""
        SELECT
            (SELECT COUNT(*)
             FROM read_parquet(?)) AS source_records,

            (SELECT COUNT(*)
             FROM read_parquet(?)) AS output_records,

            (SELECT COUNT(*) FILTER (
                WHERE ChargeCategoryCandidate IS NULL
             )
             FROM read_parquet(?)) AS missing_charge_category,

            (SELECT COUNT(*) FILTER (
                WHERE ServiceCategoryCandidate IS NULL
             )
             FROM read_parquet(?)) AS missing_service_category,

            (SELECT COUNT(*) FILTER (
                WHERE BillingAccountId IS NULL
             )
             FROM read_parquet(?)) AS missing_billing_account_id,

            (SELECT SUM(line_item_net_unblended_cost)
             FROM read_parquet(?)) AS source_net_cost,

            (SELECT SUM(BilledCostCandidate)
             FROM read_parquet(?)) AS output_billed_cost_candidate,

            (SELECT SUM(EffectiveCostCandidate)
             FROM read_parquet(?)) AS output_effective_cost_candidate
    """, [
        SOURCE_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE,
        SOURCE_FILE,
        OUTPUT_FILE,
        OUTPUT_FILE
    ]).fetchdf()

    print("\n--- FINAL VALIDATION RESULTS ---")
    print(result.to_string(index=False))

    print("\n--- VALIDATION STATUS ---")

    row = result.iloc[0]

    print("Record count:", 
          "PASS" if row["source_records"] == row["output_records"] else "FAIL")

    print("ChargeCategory:",
          "PASS" if row["missing_charge_category"] == 0 else "FAIL")

    print("ServiceCategory:",
          "PASS" if row["missing_service_category"] == 0 else "FAIL")

    print("BillingAccountId:",
          "PENDING" if row["missing_billing_account_id"] > 0 else "PASS")

    print("Cost reconciliation:",
          "PASS" if abs(
              row["source_net_cost"] -
              row["output_billed_cost_candidate"]
          ) < 0.000001 else "FAIL")

    print("\nNote: Passing these checks does not establish full FOCUS compliance.")

    con.close()


if __name__ == "__main__":
    main()
