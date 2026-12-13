import duckdb

con = duckdb.connect()

query = """
WITH top_skus AS (
    SELECT
        sku_id
    FROM read_csv_auto('data/processed/daily_sales.csv')
    GROUP BY sku_id
    ORDER BY SUM(daily_demand) DESC
    LIMIT 50
),

calendar AS (
    SELECT
        CAST(date AS DATE) AS date
    FROM generate_series(
        DATE '2022-01-01',
        DATE '2025-12-31',
        INTERVAL 1 DAY
    ) AS dates(date)
),

complete_data AS (
    SELECT
        calendar.date,
        top_skus.sku_id,
        COALESCE(daily_sales.daily_demand, 0) AS daily_demand,
        COALESCE(daily_sales.daily_revenue, 0) AS daily_revenue
    FROM calendar
    CROSS JOIN top_skus
    LEFT JOIN read_csv_auto('data/processed/daily_sales.csv') AS daily_sales
        ON calendar.date = daily_sales.date
        AND top_skus.sku_id = daily_sales.sku_id
)

SELECT *
FROM complete_data
ORDER BY sku_id, date
"""

forecast_data = con.execute(query).df()

forecast_data.to_csv(
    'data/processed/forecasting_data.csv',
    index=False
)

print("Forecasting dataset created successfully!")
print("Dataset shape:", forecast_data.shape)
print("Unique products:", forecast_data["sku_id"].nunique())
print(forecast_data.head())

con.close()