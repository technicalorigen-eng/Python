
import oracledb
import pandas as pd

connection = oracledb.connect(
    user="datauser",
    password="datauser",
    dsn="localhost:1521/XEPDB1"
)

query = """
SELECT customer_id, order_amount
FROM orders
WHERE order_status = 'COMPLETED'
"""

df = pd.read_sql(query, connection)

result = (
    df.groupby("CUSTOMER_ID")["ORDER_AMOUNT"]
      .sum()
      .reset_index(name="TOTAL_AMOUNT")
)

result = result[result["TOTAL_AMOUNT"] > 1000]

result = result.sort_values(
    "TOTAL_AMOUNT",
    ascending=False
)

print(result.to_string(index=False))

connection.close()