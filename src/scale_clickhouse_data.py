
import clickhouse_connect

client = clickhouse_connect.get_client(
    host="localhost",
    port=8123,
    username="default",
    password="finops123",
    database="finops"
)

client.command("DROP TABLE IF EXISTS cloud_billing_10m")

client.command("""
CREATE TABLE cloud_billing_10m
ENGINE = MergeTree
ORDER BY (BillingPeriodStart, CloudProvider, ServiceName)
AS SELECT * FROM cloud_billing WHERE 0
""")

columns = """
CloudProvider,
BillingPeriodStart,
BillingPeriodEnd,
ChargePeriodStart,
ChargePeriodEnd,
BillingAccountId,
SubAccountId,
ServiceName,
ResourceId,
ConsumedQuantity,
ConsumedUnit,
BillingCurrency,
RegionName,
BilledCostCandidate,
EffectiveCostCandidate,
ChargeCategoryCandidate,
ChargeClassCandidate,
ServiceCategoryCandidate,
SourceChargeType,
ProviderServiceCode,
SourcePricingModel,
SourceEffectivePrice
"""

client.command(f"""
INSERT INTO cloud_billing_10m ({columns})
SELECT {columns}
FROM cloud_billing
CROSS JOIN numbers(50)
""")

count = client.query(
    "SELECT count() FROM cloud_billing_10m"
).result_rows[0][0]

print("Scaled records:", count)

