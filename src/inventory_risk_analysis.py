import pandas as pd

# Load inventory data
df = pd.read_csv(
    "data/raw/retail_clean_dataset/inventory_snapshot.csv"
)

# Classify inventory risk
def classify_inventory(row):

    if row["stock_on_hand"] <= 0:
        return "Critical"

    elif row["stock_on_hand"] < row["safety_stock"]:
        return "Below Safety Stock"

    elif row["stock_on_hand"] <= row["reorder_point"]:
        return "Reorder Required"

    else:
        return "Healthy"


df["inventory_status"] = df.apply(
    classify_inventory,
    axis=1
)

# Calculate additional inventory metrics
df["stock_gap"] = (
    df["reorder_point"] - df["stock_on_hand"]
).clip(lower=0)

# Save detailed inventory analysis
df.to_csv(
    "data/processed/inventory_risk_analysis.csv",
    index=False
)

# Summarize inventory status
summary = (
    df.groupby("inventory_status")
    .agg(
        inventory_records=("sku_id", "count"),
        affected_stores=("store_id", "nunique"),
        affected_products=("sku_id", "nunique")
    )
    .reset_index()
)

summary.to_csv(
    "reports/inventory_risk_summary.csv",
    index=False
)

print("INVENTORY RISK ANALYSIS COMPLETED!")
print("\nINVENTORY STATUS SUMMARY")
print(summary.to_string(index=False))

print("\nTotal inventory records:", len(df))