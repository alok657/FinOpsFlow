
import duckdb

con = duckdb.connect()

result = con.execute("""
    DESCRIBE
    SELECT *
    FROM read_parquet('data/parquet/aws_billing.parquet')
""").fetchdf()

print("\n========== AWS DATASET SCHEMA ==========")
print(result.to_string(index=False))

con.close()
