import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load forecast data
df = pd.read_csv(
    "data/processed/demand_forecast_january_2026.csv",
    parse_dates=["date"]
)

sns.set_theme(style="whitegrid")

# Calculate total daily demand across all products
daily_forecast = (
    df.groupby("date")["predicted_demand"]
    .sum()
    .reset_index()
)

# Chart 1: Total daily demand forecast
plt.figure(figsize=(14, 6))

sns.lineplot(
    data=daily_forecast,
    x="date",
    y="predicted_demand",
    marker="o"
)

plt.title("Total Daily Demand Forecast - January 2026")
plt.xlabel("Date")
plt.ylabel("Predicted Demand")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "reports/daily_demand_forecast.png",
    dpi=300
)

plt.close()

# Chart 2: Top 10 products by predicted demand
top_products = (
    df.groupby("sku_id")["predicted_demand"]
    .sum()
    .nlargest(10)
    .reset_index()
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_products,
    x="predicted_demand",
    y="sku_id"
)

plt.title("Top 10 Products by Forecasted Demand")
plt.xlabel("Total Predicted Demand")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    "reports/top_10_forecast_products.png",
    dpi=300
)

plt.close()

print("Demand forecast visualizations created successfully!")
print("Saved: reports/daily_demand_forecast.png")
print("Saved: reports/top_10_forecast_products.png")