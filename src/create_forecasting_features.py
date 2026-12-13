import pandas as pd

# Load forecasting dataset
df = pd.read_csv(
    "data/processed/forecasting_data.csv",
    parse_dates=["date"]
)

# Sort by product and date
df = df.sort_values(["sku_id", "date"]).copy()

# Create historical demand features
for lag in [1, 7, 14, 28]:
    df[f"lag_{lag}"] = (
        df.groupby("sku_id")["daily_demand"].shift(lag)
    )

# Create rolling averages using only previous days
df["rolling_mean_7"] = (
    df.groupby("sku_id")["daily_demand"]
    .transform(lambda x: x.shift(1).rolling(7).mean())
)

df["rolling_mean_28"] = (
    df.groupby("sku_id")["daily_demand"]
    .transform(lambda x: x.shift(1).rolling(28).mean())
)

# Create calendar features
df["day_of_week"] = df["date"].dt.dayofweek
df["month"] = df["date"].dt.month
df["day_of_year"] = df["date"].dt.dayofyear
df["is_weekend"] = (
    df["day_of_week"].isin([5, 6]).astype(int)
)

# Convert product IDs into separate indicator columns
df = pd.get_dummies(
    df,
    columns=["sku_id"],
    dtype=int
)

# Remove rows without sufficient historical data
df = df.dropna().reset_index(drop=True)

# Save feature dataset
df.to_csv(
    "data/processed/forecasting_features.csv",
    index=False
)

print("Forecasting features created successfully!")
print("Dataset shape:", df.shape)
print(df.head())