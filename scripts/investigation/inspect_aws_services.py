
import duckdb

def main():
    con = duckdb.connect()

    query = """
        SELECT
            product_product_name,
            product_servicecode,
            COUNT(*) AS record_count,
            SUM(line_item_net_unblended_cost) AS total_cost
        FROM read_parquet('data/parquet/aws_billing.parquet')
        GROUP BY
            product_product_name,
            product_servicecode
        ORDER BY record_count DESC
    """

    result = con.execute(query).fetchdf()

    print("\n========== AWS SERVICE ANALYSIS ==========")
    print(result.to_string(index=False))

    con.close()

    print("\nAWS service analysis completed!")

if __name__ == "__main__":
    main()
