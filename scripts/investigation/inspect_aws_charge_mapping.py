
import duckdb

def main():
    con = duckdb.connect()

    query = """
        SELECT
            line_item_line_item_type,
            product_product_name,
            COUNT(*) AS record_count,
            SUM(line_item_net_unblended_cost) AS net_cost
        FROM read_parquet('data/parquet/aws_billing.parquet')
        GROUP BY
            line_item_line_item_type,
            product_product_name
        ORDER BY
            line_item_line_item_type,
            record_count DESC
    """

    result = con.execute(query).fetchdf()

    print("\n========== AWS CHARGE MAPPING ANALYSIS ==========")
    print(result.to_string(index=False))

    con.close()

if __name__ == "__main__":
    main()
