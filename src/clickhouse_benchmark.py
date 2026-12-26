
import clickhouse_connect
import time

client = clickhouse_connect.get_client(
    host='localhost',
    port=8123,
    username='default',
    password='finops123',
    database='finops'
)

print("ClickHouse connected successfully!")

result = client.query("SELECT count() FROM cloud_billing")
print("Total records:", result.result_rows[0][0])

query = """
SELECT
    toStartOfMonth(BillingPeriodStart) AS billing_month,
    CloudProvider,
    sum(EffectiveCostCandidate) AS total_effective_cost
FROM cloud_billing
GROUP BY billing_month, CloudProvider
ORDER BY billing_month, CloudProvider
"""

start = time.perf_counter()
result = client.query(query)
end = time.perf_counter()

print("\nMonthly EffectiveCost Aggregation:")
for row in result.result_rows:
    print(row)

print(f"\nQuery execution time: {end - start:.4f} seconds")
