import duckdb

# Connect to DuckDB
connection = duckdb.connect()

# Input and output files
sales_file = "data/raw/retail_clean_dataset/sales_transactions.csv"
output_file = "data/processed/customer_rfm.csv"

# Calculate customer-level RFM metrics
query = f"""
COPY (
    SELECT
        customer_id,
        DATE_DIFF('day', CAST(MAX(date) AS DATE), DATE '2026-01-01') AS recency,
        COUNT(DISTINCT receipt_id) AS frequency,
        ROUND(SUM(total_value), 2) AS monetary
    FROM read_csv_auto('{sales_file}')
    WHERE customer_id IS NOT NULL
    GROUP BY customer_id
)
TO '{output_file}' (HEADER, DELIMITER ',');

"""

connection.execute(query)

print("Customer RFM analysis completed!")
print(f"Output saved to: {output_file}")

connection.close()
