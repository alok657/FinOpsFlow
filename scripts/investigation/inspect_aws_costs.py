
import duckdb

INPUT_FILE = "data/parquet/aws_billing.parquet"


def main():
    con = duckdb.connect()

    print("\n========== AWS EFFECTIVE COST INVESTIGATION ==========")

    result = con.execute("""
        SELECT
            line_item_line_item_type AS charge_type,
            COUNT(*) AS total_records,

            COUNT(
                CASE WHEN reservation_effective_cost != 0
                THEN 1 END
            ) AS reservation_cost_records,

            COUNT(
                CASE WHEN savings_plan_savings_plan_effective_cost != 0
                THEN 1 END
            ) AS savings_plan_cost_records,

            SUM(reservation_effective_cost)
                AS reservation_effective_total,

            SUM(savings_plan_savings_plan_effective_cost)
                AS savings_plan_effective_total,

            SUM(line_item_net_unblended_cost)
                AS net_unblended_total

        FROM read_parquet(?)

        GROUP BY line_item_line_item_type

        ORDER BY line_item_line_item_type
    """, [INPUT_FILE]).fetchdf()

    print("\n--- EFFECTIVE COST BY CHARGE TYPE ---")
    print(result.to_string(index=False))

    print("\n--- NON-ZERO COMMITMENT COST RECORDS ---")

    details = con.execute("""
        SELECT
            line_item_line_item_type,
            line_item_net_unblended_cost,
            reservation_effective_cost,
            savings_plan_savings_plan_effective_cost

        FROM read_parquet(?)

        WHERE reservation_effective_cost != 0
           OR savings_plan_savings_plan_effective_cost != 0

        LIMIT 10
    """, [INPUT_FILE]).fetchdf()

    print(details.to_string(index=False))

    con.close()


if __name__ == "__main__":
    main()
