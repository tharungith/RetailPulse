
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load customer segmentation results
df = pd.read_csv("data/processed/customer_segments.csv")

# Create visualization
plt.figure(figsize=(11, 7))

sns.scatterplot(
    data=df,
    x="frequency",
    y="monetary",
    hue="cluster",
    palette="viridis",
    s=45,
    alpha=0.7
)

# Add titles and labels
plt.title(
    "Customer Segmentation Analysis",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Purchase Frequency", fontsize=12)
plt.ylabel("Total Monetary Value", fontsize=12)

plt.legend(title="Customer Cluster")
plt.grid(alpha=0.2)

# Save visualization
plt.savefig(
    "reports/customer_segments_visualization.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close()

print("Customer segmentation visualization saved successfully!")
