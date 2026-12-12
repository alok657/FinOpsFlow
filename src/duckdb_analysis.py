
import duckdb
import time

AWS_FILE = "data/parquet/aws_billing.parquet"
AZURE_FILE = "data/parquet/azure_billing.parquet"

con = duckdb.connect(database=":memory:")

print("DuckDB connected successfully!")

# AWS record count
print("\n========== AWS BILLING DATA ==========")

start = time.perf_counter()

aws_result = con.execute(f"""
    SELECT COUNT(*) AS total_records
    FROM read_parquet('{AWS_FILE}')
""").fetchdf()

aws_count_time = time.perf_counter() - start

print(aws_result)
print(f"AWS record count time: {aws_count_time:.4f} seconds")


# Azure record count
print("\n========== AZURE BILLING DATA ==========")

start = time.perf_counter()

azure_result = con.execute(f"""
    SELECT COUNT(*) AS total_records
    FROM read_parquet('{AZURE_FILE}')
""").fetchdf()

azure_count_time = time.perf_counter() - start

print(azure_result)
print(f"Azure record count time: {azure_count_time:.4f} seconds")


# AWS service-wise cost analysis
print("\n========== AWS SERVICE-WISE COST ==========")

start = time.perf_counter()

aws_cost = con.execute(f"""
    SELECT
        product_product_name AS service,
        ROUND(SUM(TRY_CAST(line_item_unblended_cost AS DOUBLE)), 2) AS total_cost
    FROM read_parquet('{AWS_FILE}')
    GROUP BY product_product_name
    ORDER BY total_cost DESC
""").fetchdf()

aws_aggregation_time = time.perf_counter() - start

print(aws_cost)
print(f"AWS aggregation time: {aws_aggregation_time:.4f} seconds")


# Azure service-wise cost analysis
print("\n========== AZURE SERVICE-WISE COST ==========")

start = time.perf_counter()

azure_cost = con.execute(f"""
    SELECT
        ServiceName AS service,
        ROUND(SUM(TRY_CAST(CostInBillingCurrency AS DOUBLE)), 2) AS total_cost
    FROM read_parquet('{AZURE_FILE}')
    GROUP BY ServiceName
    ORDER BY total_cost DESC
""").fetchdf()

azure_aggregation_time = time.perf_counter() - start

print(azure_cost)
print(f"Azure aggregation time: {azure_aggregation_time:.4f} seconds")


# Performance summary
print("\n========== PERFORMANCE SUMMARY ==========")

print(f"AWS records: {aws_result.iloc[0]['total_records']}")
print(f"Azure records: {azure_result.iloc[0]['total_records']}")

print(f"AWS count query: {aws_count_time:.4f} seconds")
print(f"Azure count query: {azure_count_time:.4f} seconds")
print(f"AWS service aggregation: {aws_aggregation_time:.4f} seconds")
print(f"Azure service aggregation: {azure_aggregation_time:.4f} seconds")

con.close()

print("\nDuckDB analysis and benchmarking completed!")
