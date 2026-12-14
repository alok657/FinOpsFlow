
import duckdb
import time
from decimal import Decimal

AWS_FILE = "data/parquet/aws_billing.parquet"
AZURE_FILE = "data/parquet/azure_billing.parquet"

# Financial calculations ke liye DECIMAL precision
DECIMAL_TYPE = "DECIMAL(18, 6)"

con = duckdb.connect(database=":memory:")


def get_grouped_total(file_path, cost_column, group_expression):
    """
    Group-wise aggregation ka total original precision mein calculate karta hai.
    """

    query = f"""
        SELECT
            SUM(group_total)
        FROM (
            SELECT
                {group_expression} AS group_key,
                SUM(
                    TRY_CAST({cost_column} AS {DECIMAL_TYPE})
                ) AS group_total
            FROM read_parquet('{file_path}')
            GROUP BY group_key
        ) grouped_data
    """

    result = con.execute(query).fetchone()[0]

    return result if result is not None else Decimal("0")


def check_invalid_costs(file_path, cost_column):
    """
    Invalid ya missing cost values ki count check karta hai.
    """

    query = f"""
        SELECT
            COUNT(*) FILTER (
                WHERE {cost_column} IS NULL
            ) AS missing_costs,

            COUNT(*) FILTER (
                WHERE {cost_column} IS NOT NULL
                AND TRY_CAST({cost_column} AS {DECIMAL_TYPE}) IS NULL
            ) AS invalid_costs

        FROM read_parquet('{file_path}')
    """

    return con.execute(query).fetchone()


try:
    print("DuckDB connected successfully!")

    # ================= AWS RECORD COUNT =================

    print("\n========== AWS BILLING DATA ==========")

    start = time.perf_counter()

    aws_result = con.execute(f"""
        SELECT COUNT(*) AS total_records
        FROM read_parquet('{AWS_FILE}')
    """).fetchdf()

    aws_count_time = time.perf_counter() - start

    print(aws_result)
    print(f"AWS record count time: {aws_count_time:.4f} seconds")


    # ================= AZURE RECORD COUNT =================

    print("\n========== AZURE BILLING DATA ==========")

    start = time.perf_counter()

    azure_result = con.execute(f"""
        SELECT COUNT(*) AS total_records
        FROM read_parquet('{AZURE_FILE}')
    """).fetchdf()

    azure_count_time = time.perf_counter() - start

    print(azure_result)
    print(f"Azure record count time: {azure_count_time:.4f} seconds")


    # ================= AWS SERVICE-WISE COST =================

    print("\n========== AWS SERVICE-WISE COST ==========")

    start = time.perf_counter()

    aws_cost = con.execute(f"""
        SELECT
            product_product_name AS service,
            SUM(
                TRY_CAST(line_item_unblended_cost AS {DECIMAL_TYPE})
            ) AS total_cost
        FROM read_parquet('{AWS_FILE}')
        GROUP BY product_product_name
        ORDER BY total_cost DESC
    """).fetchdf()

    aws_aggregation_time = time.perf_counter() - start

    print(aws_cost.round(2))
    print(f"AWS service aggregation time: {aws_aggregation_time:.4f} seconds")


    # ================= AWS DAILY COST =================

    print("\n========== AWS DAILY COST ==========")

    start = time.perf_counter()

    aws_daily_cost = con.execute(f"""
        SELECT
            CAST(line_item_usage_start_date AS DATE) AS billing_date,
            SUM(
                TRY_CAST(line_item_unblended_cost AS {DECIMAL_TYPE})
            ) AS total_cost
        FROM read_parquet('{AWS_FILE}')
        GROUP BY billing_date
        ORDER BY billing_date
    """).fetchdf()

    aws_daily_time = time.perf_counter() - start

    print(aws_daily_cost.head(10).round(2))
    print(f"AWS daily aggregation time: {aws_daily_time:.4f} seconds")


    # ================= AWS ACCOUNT-WISE COST =================

    print("\n========== AWS ACCOUNT-WISE COST ==========")

    start = time.perf_counter()

    aws_account_cost = con.execute(f"""
        SELECT
            line_item_usage_account_id AS account_id,
            SUM(
                TRY_CAST(line_item_unblended_cost AS {DECIMAL_TYPE})
            ) AS total_cost
        FROM read_parquet('{AWS_FILE}')
        GROUP BY account_id
        ORDER BY total_cost DESC
    """).fetchdf()

    aws_account_time = time.perf_counter() - start

    print(aws_account_cost.head(10).round(2))
    print(f"AWS account aggregation time: {aws_account_time:.4f} seconds")


    # ================= AZURE SERVICE-WISE COST =================

    print("\n========== AZURE SERVICE-WISE COST ==========")

    start = time.perf_counter()

    azure_cost = con.execute(f"""
        SELECT
            ServiceName AS service,
            SUM(
                TRY_CAST(CostInBillingCurrency AS {DECIMAL_TYPE})
            ) AS total_cost
        FROM read_parquet('{AZURE_FILE}')
        GROUP BY ServiceName
        ORDER BY total_cost DESC
    """).fetchdf()

    azure_aggregation_time = time.perf_counter() - start

    print(azure_cost.round(2))
    print(f"Azure service aggregation time: {azure_aggregation_time:.4f} seconds")


    # ================= AZURE DAILY COST =================

    print("\n========== AZURE DAILY COST ==========")

    start = time.perf_counter()

    azure_daily_cost = con.execute(f"""
        SELECT
            CAST(Date AS DATE) AS billing_date,
            SUM(
                TRY_CAST(CostInBillingCurrency AS {DECIMAL_TYPE})
            ) AS total_cost
        FROM read_parquet('{AZURE_FILE}')
        GROUP BY billing_date
        ORDER BY billing_date
    """).fetchdf()

    azure_daily_time = time.perf_counter() - start

    print(azure_daily_cost.head(10).round(2))
    print(f"Azure daily aggregation time: {azure_daily_time:.4f} seconds")


    # ================= AZURE ACCOUNT-WISE COST =================

    print("\n========== AZURE ACCOUNT-WISE COST ==========")

    start = time.perf_counter()

    azure_account_cost = con.execute(f"""
        SELECT
            BillingAccountId AS account_id,
            SUM(
                TRY_CAST(CostInBillingCurrency AS {DECIMAL_TYPE})
            ) AS total_cost
        FROM read_parquet('{AZURE_FILE}')
        GROUP BY BillingAccountId
        ORDER BY total_cost DESC
    """).fetchdf()

    azure_account_time = time.perf_counter() - start

    print(azure_account_cost.head(10).round(2))
    print(f"Azure account aggregation time: {azure_account_time:.4f} seconds")


    # ================= COST VALIDATION =================

    print("\n========== COST VALIDATION ==========")

    # AWS: original precision par grouped totals
    aws_service_total = get_grouped_total(
        AWS_FILE,
        "line_item_unblended_cost",
        "product_product_name"
    )

    aws_daily_total = get_grouped_total(
        AWS_FILE,
        "line_item_unblended_cost",
        "CAST(line_item_usage_start_date AS DATE)"
    )

    aws_account_total = get_grouped_total(
        AWS_FILE,
        "line_item_unblended_cost",
        "line_item_usage_account_id"
    )

    # Azure: original precision par grouped totals
    azure_service_total = get_grouped_total(
        AZURE_FILE,
        "CostInBillingCurrency",
        "ServiceName"
    )

    azure_daily_total = get_grouped_total(
        AZURE_FILE,
        "CostInBillingCurrency",
        "CAST(Date AS DATE)"
    )

    azure_account_total = get_grouped_total(
        AZURE_FILE,
        "CostInBillingCurrency",
        "BillingAccountId"
    )

    tolerance = Decimal("0.01")

    aws_difference = max(
        aws_service_total,
        aws_daily_total,
        aws_account_total
    ) - min(
        aws_service_total,
        aws_daily_total,
        aws_account_total
    )

    azure_difference = max(
        azure_service_total,
        azure_daily_total,
        azure_account_total
    ) - min(
        azure_service_total,
        azure_daily_total,
        azure_account_total
    )

    aws_validation = aws_difference <= tolerance
    azure_validation = azure_difference <= tolerance

    print("\nAWS totals:")
    print(f"Service-wise total: {aws_service_total:.2f}")
    print(f"Daily total: {aws_daily_total:.2f}")
    print(f"Account-wise total: {aws_account_total:.2f}")
    print(f"Maximum difference: {aws_difference:.6f}")
    print("AWS totals match:", aws_validation)

    print("\nAzure totals:")
    print(f"Service-wise total: {azure_service_total:.2f}")
    print(f"Daily total: {azure_daily_total:.2f}")
    print(f"Account-wise total: {azure_account_total:.2f}")
    print(f"Maximum difference: {azure_difference:.6f}")
    print("Azure totals match:", azure_validation)


    # ================= DATA QUALITY CHECK =================

    print("\n========== COST DATA QUALITY CHECK ==========")

    aws_missing, aws_invalid = check_invalid_costs(
        AWS_FILE, "line_item_unblended_cost"
    )

    azure_missing, azure_invalid = check_invalid_costs(
        AZURE_FILE, "CostInBillingCurrency"
    )

    print("\nAWS:")
    print(f"Missing cost values: {aws_missing}")
    print(f"Invalid cost values: {aws_invalid}")

    print("\nAzure:")
    print(f"Missing cost values: {azure_missing}")
    print(f"Invalid cost values: {azure_invalid}")


    # ================= PERFORMANCE SUMMARY =================

    print("\n========== PERFORMANCE SUMMARY ==========")

    print(f"AWS records: {aws_result.iloc[0]['total_records']}")
    print(f"Azure records: {azure_result.iloc[0]['total_records']}")

    print("\n--- Query Execution Times ---")

    print(f"AWS count query: {aws_count_time:.4f} seconds")
    print(f"Azure count query: {azure_count_time:.4f} seconds")

    print(f"AWS service aggregation: {aws_aggregation_time:.4f} seconds")
    print(f"Azure service aggregation: {azure_aggregation_time:.4f} seconds")

    print(f"AWS daily aggregation: {aws_daily_time:.4f} seconds")
    print(f"Azure daily aggregation: {azure_daily_time:.4f} seconds")

    print(f"AWS account aggregation: {aws_account_time:.4f} seconds")
    print(f"Azure account aggregation: {azure_account_time:.4f} seconds")

finally:
    con.close()
    print("\nDuckDB connection closed.")

print("\nDuckDB analysis and benchmarking completed!")
