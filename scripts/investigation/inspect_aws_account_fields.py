
import duckdb

INPUT_FILE = "data/parquet/aws_billing.parquet"


def main():
    con = duckdb.connect()

    print("\n========== AWS ACCOUNT STRUCTURE INVESTIGATION ==========")

    # 1. Inspect all available source columns
    columns = con.execute("""
        DESCRIBE
        SELECT *
        FROM read_parquet(?)
    """, [INPUT_FILE]).fetchdf()

    print("\n--- ACCOUNT-RELATED COLUMNS ---")

    account_columns = columns[
        columns["column_name"].str.contains(
            "account|payer|billing|organization",
            case=False,
            na=False
        )
    ]

    print(account_columns.to_string(index=False))

    # 2. Usage account summary
    accounts = con.execute("""
        SELECT
            CAST(line_item_usage_account_id AS VARCHAR)
                AS usage_account_id,

            COUNT(*) AS record_count,

            SUM(line_item_net_unblended_cost)
                AS total_cost

        FROM read_parquet(?)

        GROUP BY line_item_usage_account_id

        ORDER BY record_count DESC
    """, [INPUT_FILE]).fetchdf()

    print("\n--- USAGE ACCOUNT SUMMARY ---")
    print(accounts.to_string(index=False))

    # 3. Check available account ID values
    account_check = con.execute("""
        SELECT
            COUNT(*) AS total_records,

            COUNT(line_item_usage_account_id)
                AS populated_usage_account_ids,

            COUNT(DISTINCT line_item_usage_account_id)
                AS unique_usage_accounts

        FROM read_parquet(?)
    """, [INPUT_FILE]).fetchdf()

    print("\n--- ACCOUNT FIELD VALIDATION ---")
    print(account_check.to_string(index=False))

    con.close()


if __name__ == "__main__":
    main()
