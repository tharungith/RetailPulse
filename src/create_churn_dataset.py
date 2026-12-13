
import duckdb

# ==========================================
# 1. CONNECT TO DUCKDB
# ==========================================

con = duckdb.connect()

sales_path = "data/raw/retail_clean_dataset/sales_transactions.csv"

# ==========================================
# 2. DEFINE ANALYSIS PERIODS
# ==========================================

query = f"""
WITH customer_features AS (

    SELECT
        customer_id,

        COUNT(DISTINCT receipt_id) FILTER (
            WHERE CAST(date AS DATE) < DATE '2025-10-03'
        ) AS frequency,

        SUM(total_value) FILTER (
            WHERE CAST(date AS DATE) < DATE '2025-10-03'
        ) AS monetary,

        MAX(CAST(date AS DATE)) FILTER (
            WHERE CAST(date AS DATE) < DATE '2025-10-03'
        ) AS last_purchase_date

    FROM read_csv_auto('{sales_path}')
    GROUP BY customer_id
),

customer_labels AS (

    SELECT
        customer_id,

        CASE
            WHEN COUNT(*) FILTER (
                WHERE CAST(date AS DATE)
                BETWEEN DATE '2025-10-03' AND DATE '2025-12-31'
            ) = 0
            THEN 1
            ELSE 0
        END AS churn

    FROM read_csv_auto('{sales_path}')
    GROUP BY customer_id
)

SELECT
    f.customer_id,

    DATE_DIFF(
        'day',
        f.last_purchase_date,
        DATE '2025-10-03'
    ) AS recency,

    f.frequency,
    f.monetary,
    l.churn

FROM customer_features f
JOIN customer_labels l
    ON f.customer_id = l.customer_id

WHERE f.last_purchase_date IS NOT NULL
"""

# ==========================================
# 3. SAVE CHURN DATASET
# ==========================================

con.execute(f"""
COPY ({query})
TO 'data/processed/customer_churn.csv'
(HEADER, DELIMITER ',')
""")

print("Customer churn dataset created successfully!")

# ==========================================
# 4. DISPLAY CHURN DISTRIBUTION
# ==========================================

result = con.execute("""
SELECT
    churn,
    COUNT(*) AS customers
FROM read_csv_auto('data/processed/customer_churn.csv')
GROUP BY churn
ORDER BY churn
""").df()

print("\nCUSTOMER CHURN DISTRIBUTION")
print(result.to_string(index=False))

con.close()


