
import duckdb

def main():
    con = duckdb.connect()

    query = """
        SELECT
            MIN(bill_billing_period_start_date)
                AS billing_period_start_min,

            MAX(bill_billing_period_start_date)
                AS billing_period_start_max,

            MIN(bill_billing_period_end_date)
                AS billing_period_end_min,

            MAX(bill_billing_period_end_date)
                AS billing_period_end_max,

            MIN(line_item_usage_start_date)
                AS usage_start_min,

            MAX(line_item_usage_start_date)
                AS usage_start_max,

            MIN(line_item_usage_end_date)
                AS usage_end_min,

            MAX(line_item_usage_end_date)
                AS usage_end_max,

            COUNT(*) AS total_records

        FROM read_parquet('data/parquet/aws_billing.parquet')
    """

    result = con.execute(query).fetchdf()

    print("\n========== AWS DATE FIELD ANALYSIS ==========")
    print(result.to_string(index=False))

    con.close()

if __name__ == "__main__":
    main()
