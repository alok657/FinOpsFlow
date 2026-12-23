
import duckdb

INPUT_FILE = "data/parquet/aws_billing.parquet"


def main():
    con = duckdb.connect()

    print("\n========== FEE AND DISCOUNT RECORD DETAILS ==========")

    # 1. Summary of Fee and Discount records
    summary = con.execute("""
        SELECT
            line_item_line_item_type AS charge_type,

            COUNT(*) AS total_records,

            COUNT(
                NULLIF(
                    reservation_reservation_a_r_n,
                    'Not Applicable'
                )
            ) AS actual_reservation_ids,

            COUNT(
                NULLIF(
                    savings_plan_savings_plan_a_r_n,
                    'Not Applicable'
                )
            ) AS actual_savings_plan_ids,

            SUM(line_item_usage_amount)
                AS total_usage_amount,

            SUM(line_item_unblended_cost)
                AS total_unblended_cost,

            SUM(line_item_net_unblended_cost)
                AS total_net_cost

        FROM read_parquet(?)

        WHERE line_item_line_item_type IN ('Fee', 'Discount')

        GROUP BY line_item_line_item_type

        ORDER BY line_item_line_item_type
    """, [INPUT_FILE]).fetchdf()

    print("\n--- SUMMARY ---")
    print(summary.to_string(index=False))

    # 2. Inspect individual source records
    details = con.execute("""
        SELECT
            line_item_line_item_type,
            line_item_usage_type,
            line_item_operation,
            line_item_usage_amount,
            pricing_unit,
            line_item_unblended_cost,
            line_item_net_unblended_cost,
            reservation_reservation_a_r_n,
            savings_plan_savings_plan_a_r_n,
            line_item_resource_id

        FROM read_parquet(?)

        WHERE line_item_line_item_type IN ('Fee', 'Discount')

        LIMIT 10
    """, [INPUT_FILE]).fetchdf()

    print("\n--- SAMPLE RECORDS ---")
    print(details.to_string(index=False))

    # 3. Check Fee and Discount distribution by service
    service_analysis = con.execute("""
        SELECT
            line_item_line_item_type AS charge_type,
            product_product_name AS service_name,
            COUNT(*) AS records,
            SUM(line_item_net_unblended_cost) AS total_net_cost

        FROM read_parquet(?)

        WHERE line_item_line_item_type IN ('Fee', 'Discount')

        GROUP BY
            line_item_line_item_type,
            product_product_name

        ORDER BY
            charge_type,
            service_name
    """, [INPUT_FILE]).fetchdf()

    print("\n--- SERVICE-WISE ANALYSIS ---")
    print(service_analysis.to_string(index=False))

    con.close()

    print("\nFee and Discount inspection completed!")


if __name__ == "__main__":
    main()
