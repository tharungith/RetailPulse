# RetailPulse – AI-Powered Customer Analytics & Demand Forecasting

RetailPulse is an end-to-end retail analytics project that transforms large-scale retail transaction data into actionable business insights using Python, machine learning, and interactive visualization.

The project combines customer segmentation, demand forecasting, and inventory risk analysis in a unified Streamlit dashboard.

## Project Objectives

- Understand customer purchasing behavior through RFM analysis.
- Identify meaningful customer segments using K-Means clustering.
- Forecast future product demand using machine learning.
- Identify inventory shortages and products requiring replenishment.
- Present business insights through an interactive dashboard.

## Key Features

### 1. Customer Analytics
- Recency, Frequency, and Monetary (RFM) analysis.
- Customer segmentation using K-Means clustering.
- Customer segment summaries and visualizations.

### 2. Demand Forecasting
- Daily sales aggregation using DuckDB.
- Time-series feature engineering.
- Random Forest regression model.
- Recursive 30-day demand forecasting for 50 selected products.

### 3. Inventory Risk Analysis
- Inventory health classification.
- Critical stock identification.
- Safety stock and reorder-level analysis.
- Store-level inventory risk reporting.

### 4. Interactive Dashboard
- Built with Streamlit and Plotly.
- Dark-themed interface.
- Business performance KPIs.
- Customer, demand, and inventory visualizations.
- Interactive filters and analytics pages.

## Model Performance

The Random Forest demand forecasting model achieved the following results on the held-out test period:

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 13.12 |
| Root Mean Squared Error (RMSE) | 25.35 |
| R² Score | 0.9659 |

These metrics represent one-step-ahead test predictions using actual historical lag values. They should not be interpreted as guaranteed accuracy for the full recursive forecast horizon.

## Inventory Analysis Results

The clean inventory dataset contained 21,228 store-product records.

| Inventory Status | Records |
|---|---:|
| Healthy | 15,366 |
| Reorder Required | 2,039 |
| Below Safety Stock | 1,013 |
| Critical | 2,810 |

A total of 5,862 records were classified as requiring inventory attention.

## Technology Stack

- **Programming:** Python
- **Data Processing:** Pandas, NumPy, DuckDB
- **Machine Learning:** Scikit-learn
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Dashboard:** Streamlit
- **Development:** VS Code, Jupyter Notebook

## Project Structure

```text
RetailPulse/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── processed/
│
├── docs/
│   └── project_report.md
│
├── models/
│
├── reports/
│
├── src/
│   ├── create_customer_rfm.py
│   ├── customer_segmentation.py
│   ├── prepare_daily_sales.py
│   ├── prepare_forecasting_data.py
│   ├── create_forecasting_features.py
│   ├── train_demand_model.py
│   ├── forecast_next_30_days.py
│   ├── inventory_risk_analysis.py
│   └── visualization scripts
│
├── .gitignore
└── README.md
```

## Dataset

The project uses a synthetic retail dataset containing approximately:

- 10 million sales transactions.
- 10,000 customers.
- 5,000 products.
- 30 retail stores.
- Four years of historical data (2022–2025).

Both clean and contaminated dataset versions were provided for data quality investigation.

Raw datasets are excluded from this repository because of their size. Obtain the dataset separately and place the extracted folders inside `data/raw/`.

## Run the Dashboard Locally

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd RetailPulse
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

## Important Notes

- The dashboard uses precomputed processed datasets stored in `data/processed/`.
- Raw datasets and large trained model files are not included in the GitHub repository.
- The January 2026 forecast is a historical project output, not a live forecast.
- Churn prediction was not included because the available dataset did not provide a meaningful churn target.

## Project Outcome

RetailPulse demonstrates an end-to-end retail analytics workflow, from data quality investigation and feature engineering to machine learning, inventory analysis, and interactive business intelligence.

The project showcases practical skills in Python, data engineering, machine learning, and dashboard development.
## Live Dashboard

Explore the deployed RetailPulse application:

**[Open RetailPulse Dashboard](https://retailpulse-tharun.streamlit.app/)**

The interactive dashboard includes customer segmentation, demand forecasting, and inventory risk analytics.
