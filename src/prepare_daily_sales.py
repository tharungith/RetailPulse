import duckdb

# Connect to DuckDB
con = duckdb.connect()

# Read sales transactions and aggregate them by date and SKU
query = """
SELECT
    CAST(date AS DATE) AS date,
    sku_id,
    SUM(quantity) AS daily_demand,
    SUM(total_value) AS daily_revenue
FROM read_csv_auto(
    'data/raw/retail_clean_dataset/sales_transactions.csv'
)
GROUP BY
    CAST(date AS DATE),
    sku_id
ORDER BY
    date,
    sku_id
"""

# Execute the query
daily_sales = con.execute(query).df()

# Save the aggregated data
daily_sales.to_csv(
    'data/processed/daily_sales.csv',
    index=False
)

# Display results
print("Daily sales dataset created successfully!")
print("Dataset shape:", daily_sales.shape)
print(daily_sales.head())

con.close()