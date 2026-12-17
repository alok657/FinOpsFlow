
import duckdb

def main():
    con = duckdb.connect()

    print("\n========== AWS LINE ITEM TYPES ==========")
    aws_types = con.execute("""
        SELECT
            line_item_line_item_type,
            COUNT(*) AS record_count,
            SUM(line_item_unblended_cost) AS total_cost
        FROM read_parquet('data/parquet/aws_billing.parquet')
        GROUP BY line_item_line_item_type
        ORDER BY line_item_line_item_type
    """).fetchdf()

    print(aws_types.to_string(index=False))

    print("\n========== AZURE CHARGE TYPES ==========")
    azure_charges = con.execute("""
        SELECT
            ChargeType,
            COUNT(*) AS record_count,
            SUM(CostInBillingCurrency) AS total_cost
        FROM read_parquet('data/parquet/azure_billing.parquet')
        GROUP BY ChargeType
        ORDER BY ChargeType
    """).fetchdf()

    print(azure_charges.to_string(index=False))

    print("\n========== AZURE PRICING MODELS ==========")
    pricing_models = con.execute("""
        SELECT
            PricingModel,
            COUNT(*) AS record_count
        FROM read_parquet('data/parquet/azure_billing.parquet')
        GROUP BY PricingModel
        ORDER BY PricingModel
    """).fetchdf()

    print(pricing_models.to_string(index=False))

    con.close()
    print("\nFOCUS source field inspection completed!")


if __name__ == "__main__":
    main()
