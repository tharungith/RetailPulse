# RetailPulse – Customer Analytics & Demand Forecasting

## 1. Project Overview

RetailPulse is a retail analytics project designed to analyze customer purchasing behaviour, identify customer segments, and support data-driven retail decisions.

## 2. Customer Data Analysis

Customer purchasing behaviour was analyzed using RFM (Recency, Frequency, Monetary) analysis.

The following metrics were calculated:

- **Recency:** Number of days since the customer's last purchase.
- **Frequency:** Number of distinct purchase receipts.
- **Monetary:** Total customer spending.

The analysis produced RFM metrics for 10,000 customers.

## 3. Customer Segmentation

K-Means clustering was implemented using Scikit-learn.

### Methodology

1. Loaded customer RFM data.
2. Selected recency, frequency and monetary features.
3. Standardized the features using StandardScaler.
4. Applied the Elbow Method to examine cluster counts.
5. Implemented K-Means with four clusters.

### Customer Segment Results

| Cluster | Customers |
|---|---:|
| 0 | 1,668 |
| 1 | 1,020 |
| 2 | 5,433 |
| 3 | 1,879 |
| **Total** | **10,000** |

### Segment Interpretation

- **Cluster 0:** Less recent customers.
- **Cluster 1:** Premium high-value customers.
- **Cluster 2:** Regular customers.
- **Cluster 3:** Loyal high-spending customers.

These interpretations are based on the average RFM values of each cluster.

## 4. Visualizations

The Elbow Method graph was generated to examine the appropriate number of clusters.

A customer segmentation scatter plot was also created to visualize purchase frequency against monetary value.

## 5. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- DuckDB
- Streamlit (planned dashboard component)
