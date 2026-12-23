
import duckdb

def main():
    con = duckdb.connect()

    queries = {
        "Billing Currency": """
            SELECT line_item_line_item_currency_code,
                   COUNT(*) AS records
            FROM read_parquet('data/parquet/aws_billing.parquet')
            GROUP BY 1
        """,
        "AWS Regions": """
            SELECT product_region,
                   COUNT(*) AS records
            FROM read_parquet('data/parquet/aws_billing.parquet')
            GROUP BY 1
            ORDER BY records DESC
            LIMIT 20
        """,
        "Pricing Units": """
            SELECT pricing_unit,
                   COUNT(*) AS records
            FROM read_parquet('data/parquet/aws_billing.parquet')
            GROUP BY 1
            ORDER BY records DESC
            LIMIT 20
        """
    }

    # Currency source column has its exact name below.
    queries["Billing Currency"] = """
        SELECT line_item_currency_code,
               COUNT(*) AS records
        FROM read_parquet('data/parquet/aws_billing.parquet')
        GROUP BY 1
    """

    for title, query in queries.items():
        print(f"\n========== {title.upper()} ==========")
        print(con.execute(query).fetchdf().to_string(index=False))

    print("\n========== CONSUMED QUANTITY ==========")
    quantity = con.execute("""
        SELECT
            MIN(line_item_usage_amount) AS minimum_quantity,
            MAX(line_item_usage_amount) AS maximum_quantity,
            COUNT(*) AS total_records,
            COUNT(line_item_usage_amount) AS non_null_records
        FROM read_parquet('data/parquet/aws_billing.parquet')
    """).fetchdf()

    print(quantity.to_string(index=False))
    con.close()

if __name__ == "__main__":
    main()
