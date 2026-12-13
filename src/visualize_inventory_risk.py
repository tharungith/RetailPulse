import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load inventory risk data
df = pd.read_csv(
    "data/processed/inventory_risk_analysis.csv"
)

sns.set_theme(style="whitegrid")

# Chart 1: Inventory status distribution
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="inventory_status",
    order=[
        "Critical",
        "Below Safety Stock",
        "Reorder Required",
        "Healthy"
    ]
)

plt.title("Inventory Risk Distribution")
plt.xlabel("Inventory Status")
plt.ylabel("Number of Records")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(
    "reports/inventory_risk_distribution.png",
    dpi=300
)

plt.close()

# Chart 2: Top 10 products with critical inventory
critical_products = (
    df[df["inventory_status"] == "Critical"]
    .groupby("sku_id")
    .size()
    .nlargest(10)
    .reset_index(name="critical_records")
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=critical_products,
    x="critical_records",
    y="sku_id"
)

plt.title("Top 10 Products with Critical Inventory")
plt.xlabel("Critical Inventory Records")
plt.ylabel("Product")
plt.tight_layout()

plt.savefig(
    "reports/top_10_critical_products.png",
    dpi=300
)

plt.close()

# Chart 3: Inventory risk by store
risk_by_store = (
    df[df["inventory_status"] != "Healthy"]
    .groupby("store_id")
    .size()
    .reset_index(name="at_risk_records")
    .sort_values("at_risk_records", ascending=False)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=risk_by_store,
    x="store_id",
    y="at_risk_records"
)

plt.title("Inventory Risk by Store")
plt.xlabel("Store")
plt.ylabel("At-Risk Inventory Records")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/inventory_risk_by_store.png",
    dpi=300
)

plt.close()

print("Inventory risk visualizations created successfully!")
print("Saved 3 charts in reports/")