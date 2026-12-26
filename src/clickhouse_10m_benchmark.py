
import clickhouse_connect
import time
import statistics

client = clickhouse_connect.get_client(
    host="localhost",
    port=8123,
    username="default",
    password="finops123",
    database="finops"
)

count = client.query(
    "SELECT count() FROM cloud_billing_10m"
).result_rows[0][0]

print("Total Records:", count)

query = """
SELECT
    toStartOfMonth(BillingPeriodStart) AS billing_month,
    CloudProvider,
    sum(EffectiveCostCandidate) AS total_effective_cost
FROM cloud_billing_10m
GROUP BY billing_month, CloudProvider
ORDER BY billing_month, CloudProvider
"""

# Warm-up run
client.query(query)

# Benchmark: 5 runs
times = []

for i in range(5):
    start = time.perf_counter()
    result = client.query(query)
    elapsed = time.perf_counter() - start
    times.append(elapsed)
    print(f"Run {i+1}: {elapsed:.4f} seconds")

print("\nMonthly EffectiveCost Results:")
for row in result.result_rows:
    print(row)

print("\nBenchmark Summary")
print("Minimum:", round(min(times), 4), "seconds")
print("Average:", round(statistics.mean(times), 4), "seconds")
print("Median:", round(statistics.median(times), 4), "seconds")
print("Target (<1 second):", "PASS" if statistics.median(times) < 1 else "NOT MET")
