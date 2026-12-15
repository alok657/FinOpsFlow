
import duckdb
import time
import statistics
import pandas as pd

AWS_FILE = "data/parquet/aws_billing.parquet"
AZURE_FILE = "data/parquet/azure_billing.parquet"

REPETITIONS = 5

con = duckdb.connect(database=":memory:")

# All benchmark queries
queries = {
    "AWS Record Count": f"""
        SELECT COUNT(*)
        FROM read_parquet('{AWS_FILE}')
    """,

    "Azure Record Count": f"""
        SELECT COUNT(*)
        FROM read_parquet('{AZURE_FILE}')
    """,

    "AWS Service Aggregation": f"""
        SELECT
            product_product_name,
            SUM(TRY_CAST(line_item_unblended_cost AS DECIMAL(18, 6)))
        FROM read_parquet('{AWS_FILE}')
        GROUP BY product_product_name
    """,

    "Azure Service Aggregation": f"""
        SELECT
            ServiceName,
            SUM(TRY_CAST(CostInBillingCurrency AS DECIMAL(18, 6)))
        FROM read_parquet('{AZURE_FILE}')
        GROUP BY ServiceName
    """,

    "AWS Daily Aggregation": f"""
        SELECT
            CAST(line_item_usage_start_date AS DATE),
            SUM(TRY_CAST(line_item_unblended_cost AS DECIMAL(18, 6)))
        FROM read_parquet('{AWS_FILE}')
        GROUP BY CAST(line_item_usage_start_date AS DATE)
    """,

    "Azure Daily Aggregation": f"""
        SELECT
            CAST(Date AS DATE),
            SUM(TRY_CAST(CostInBillingCurrency AS DECIMAL(18, 6)))
        FROM read_parquet('{AZURE_FILE}')
        GROUP BY CAST(Date AS DATE)
    """,

    "AWS Account Aggregation": f"""
        SELECT
            line_item_usage_account_id,
            SUM(TRY_CAST(line_item_unblended_cost AS DECIMAL(18, 6)))
        FROM read_parquet('{AWS_FILE}')
        GROUP BY line_item_usage_account_id
    """,

    "Azure Account Aggregation": f"""
        SELECT
            BillingAccountId,
            SUM(TRY_CAST(CostInBillingCurrency AS DECIMAL(18, 6)))
        FROM read_parquet('{AZURE_FILE}')
        GROUP BY BillingAccountId
    """
}

benchmark_results = []

try:
    print("DuckDB connected successfully!")
    print("\n========== REPEATED QUERY BENCHMARK ==========")
    print(f"Measured repetitions per query: {REPETITIONS}")
    print("One warm-up execution will be excluded from measurements.")

    for query_name, query in queries.items():

        print(f"\nRunning: {query_name}")

        # Warm-up run (not included in measurements)
        con.execute(query).fetchall()

        execution_times = []

        # Repeated benchmark runs
        for run_number in range(1, REPETITIONS + 1):

            start = time.perf_counter()

            con.execute(query).fetchall()

            elapsed = time.perf_counter() - start

            execution_times.append(elapsed)

            print(
                f"Run {run_number}: {elapsed:.4f} seconds"
            )

        # Calculate performance statistics
        average_time = statistics.mean(execution_times)
        median_time = statistics.median(execution_times)
        minimum_time = min(execution_times)
        maximum_time = max(execution_times)

        benchmark_results.append({
            "Query": query_name,
            "Average (sec)": round(average_time, 4),
            "Median (sec)": round(median_time, 4),
            "Minimum (sec)": round(minimum_time, 4),
            "Maximum (sec)": round(maximum_time, 4)
        })

    # Display final benchmark report
    results_df = pd.DataFrame(benchmark_results)

    print("\n========== FINAL BENCHMARK REPORT ==========")
    print(results_df.to_string(index=False))

    # Save benchmark results
    results_df.to_csv(
        "reports/repeated_benchmark_results.csv",
        index=False
    )

    print("\nBenchmark results saved to:")
    print("reports/repeated_benchmark_results.csv")

finally:
    con.close()
    print("\nDuckDB connection closed.")

print("\nRepeated benchmarking completed successfully!")
