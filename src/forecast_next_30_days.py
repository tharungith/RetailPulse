import pandas as pd
import joblib

# Load trained model and feature names
saved_model = joblib.load(
    "models/demand_forecasting_model.pkl"
)

model = saved_model["model"]
feature_columns = saved_model["features"]

# Load historical daily demand
df = pd.read_csv(
    "data/processed/forecasting_data.csv",
    parse_dates=["date"]
)

# Forecast settings
forecast_dates = pd.date_range(
    start="2026-01-01",
    periods=30,
    freq="D"
)

forecast_results = []

# Forecast separately for each product
for sku_id, group in df.groupby("sku_id"):

    group = group.sort_values("date")

    # Keep the last 28 days of actual demand
    history = group["daily_demand"].tail(28).tolist()

    for forecast_date in forecast_dates:

        # Create forecasting features
        features = {
            "lag_1": history[-1],
            "lag_7": history[-7],
            "lag_14": history[-14],
            "lag_28": history[-28],
            "rolling_mean_7": sum(history[-7:]) / 7,
            "rolling_mean_28": sum(history[-28:]) / 28,
            "day_of_week": forecast_date.dayofweek,
            "month": forecast_date.month,
            "day_of_year": forecast_date.dayofyear,
            "is_weekend": int(forecast_date.dayofweek in [5, 6])
        }

        # Add product indicator columns
        for column in feature_columns:
            if column.startswith("sku_id_"):
                features[column] = int(
                    column == f"sku_id_{sku_id}"
                )

        # Arrange features in the model's expected order
        input_data = pd.DataFrame(
            [features],
            columns=feature_columns
        )

        # Predict demand
        prediction = max(
            0,
            model.predict(input_data)[0]
        )

        # Save prediction
        forecast_results.append({
            "date": forecast_date,
            "sku_id": sku_id,
            "predicted_demand": prediction
        })

        # Use prediction as history for the next day
        history.append(prediction)

# Create forecast DataFrame
forecast_df = pd.DataFrame(forecast_results)

# Save forecast
forecast_df.to_csv(
    "data/processed/demand_forecast_january_2026.csv",
    index=False
)

# Display summary
print("30-DAY DEMAND FORECAST CREATED SUCCESSFULLY!")
print("Forecast shape:", forecast_df.shape)
print("Products:", forecast_df["sku_id"].nunique())
print("Forecast dates:",
      forecast_df["date"].min(),
      "to",
      forecast_df["date"].max())

print("\nFORECAST SAMPLE")
print(forecast_df.head(10))

print("\nTOTAL PREDICTED DEMAND:",
      round(forecast_df["predicted_demand"].sum(), 2))