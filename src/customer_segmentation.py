
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# ==========================================
# 1. LOAD CUSTOMER RFM DATA
# ==========================================

df = pd.read_csv("data/processed/customer_rfm.csv")

print("Customer data shape:", df.shape)

# ==========================================
# 2. SELECT CUSTOMER BEHAVIOUR FEATURES
# ==========================================

features = ["recency", "frequency", "monetary"]
X = df[features]

# ==========================================
# 3. SCALE CUSTOMER DATA
# ==========================================

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Scaled data shape:", X_scaled.shape)

# ==========================================
# 4. ELBOW METHOD
# ==========================================

inertia_values = []
cluster_range = range(2, 11)

for k in cluster_range:

    model = KMeans(
        n_clusters=k,
        init="random",
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)
    inertia_values.append(model.inertia_)

# ==========================================
# 5. SAVE ELBOW GRAPH
# ==========================================

plt.figure(figsize=(8, 5))

plt.plot(
    cluster_range,
    inertia_values,
    marker="o"
)

plt.title("Elbow Method for Customer Segmentation")
plt.xlabel("Number of Clusters")
plt.ylabel("Inertia")
plt.xticks(list(cluster_range))
plt.grid(True)

plt.savefig(
    "reports/elbow_method.png",
    dpi=150,
    bbox_inches="tight"
)

plt.close()

print("Elbow plot saved successfully!")

# ==========================================
# 6. FINAL CUSTOMER SEGMENTATION
# ==========================================

final_model = KMeans(
    n_clusters=4,
    init="random",
    random_state=42,
    n_init=10
)

df["cluster"] = final_model.fit_predict(X_scaled)

# ==========================================
# 7. SAVE CUSTOMER SEGMENTS
# ==========================================

df.to_csv(
    "data/processed/customer_segments.csv",
    index=False
)

print("Customer segment assignments saved!")

# ==========================================
# 8. CUSTOMER SEGMENT SUMMARY
# ==========================================

segment_summary = df.groupby("cluster").agg(
    customers=("customer_id", "count"),
    avg_recency=("recency", "mean"),
    avg_frequency=("frequency", "mean"),
    avg_monetary=("monetary", "mean")
).round(2)

segment_summary.to_csv(
    "reports/customer_segment_summary.csv"
)

# ==========================================
# 9. DISPLAY RESULTS
# ==========================================

print("\nCUSTOMER SEGMENT SUMMARY")
print(segment_summary.to_string())

print("\nCUSTOMER SEGMENTATION COMPLETED SUCCESSFULLY!")

