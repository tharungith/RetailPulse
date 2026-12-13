import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load feature dataset
df = pd.read_csv(
    "data/processed/forecasting_features.csv",
    parse_dates=["date"]
)

# Define features and target
excluded_columns = ["date", "daily_demand", "daily_revenue"]

feature_columns = [
    col for col in df.columns
    if col not in excluded_columns
]

X = df[feature_columns]
y = df["daily_demand"]

# Split data chronologically
train_mask = df["date"] < "2025-10-01"

X_train = X[train_mask]
X_test = X[~train_mask]

y_train = y[train_mask]
y_test = y[~train_mask]

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Initialize Random Forest
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

# Train model
print("\nTraining Random Forest model...")

model.fit(X_train, y_train)

# Generate predictions
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("\nDEMAND FORECASTING MODEL RESULTS")
print("--------------------------------")
print(f"MAE:  {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R2 Score: {r2:.4f}")

# Save trained model and feature columns
joblib.dump(
    {
        "model": model,
        "features": feature_columns
    },
    "models/demand_forecasting_model.pkl"
)

# Save evaluation metrics
with open("reports/demand_forecasting_metrics.txt", "w") as file:
    file.write("DEMAND FORECASTING MODEL RESULTS\n")
    file.write("--------------------------------\n")
    file.write(f"MAE: {mae:.2f}\n")
    file.write(f"RMSE: {rmse:.2f}\n")
    file.write(f"R2 Score: {r2:.4f}\n")

print("\nModel saved successfully!")
print("Evaluation metrics saved successfully!")