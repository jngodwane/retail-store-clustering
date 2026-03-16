import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# Load data
df = pd.read_csv("store_clustering_data.csv")

feature_cols = [
    "avg_monthly_sales",
    "avg_basket_size",
    "monthly_customer_count",
    "premium_product_mix",
    "promo_response_rate",
    "stockout_rate",
]

X = df[feature_cols].copy()

# Scale
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Cluster
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)

# PCA for visualization
pca = PCA(n_components=2)
components = pca.fit_transform(X_scaled)
df["pc1"] = components[:, 0]
df["pc2"] = components[:, 1]

# Cluster profiles
cluster_profile = (
    df.groupby("cluster")[feature_cols]
    .mean()
    .round(2)
    .reset_index()
)

# Name clusters
cluster_names = {}
for _, row in cluster_profile.iterrows():
    c = int(row["cluster"])
    if row["premium_product_mix"] > 0.32 and row["avg_monthly_sales"] > 160000:
        cluster_names[c] = "High-Value Premium Stores"
    elif row["promo_response_rate"] > 0.37:
        cluster_names[c] = "Promotion-Sensitive Stores"
    elif row["monthly_customer_count"] < 15000:
        cluster_names[c] = "Low-Traffic Rural Stores"
    else:
        cluster_names[c] = "Balanced Family Stores"

df["cluster_name"] = df["cluster"].map(cluster_names)
cluster_profile["cluster_name"] = cluster_profile["cluster"].map(cluster_names)

# Product allocation recommendation
def recommend_allocation(row):
    if row["cluster_name"] == "High-Value Premium Stores":
        return "Increase premium assortment, imported products, convenience ranges"
    elif row["cluster_name"] == "Promotion-Sensitive Stores":
        return "Prioritize value packs, promotional lines, bulk staples"
    elif row["cluster_name"] == "Low-Traffic Rural Stores":
        return "Focus on essential products, reduce long-tail assortment"
    else:
        return "Balanced assortment with family packs and core categories"

df["allocation_recommendation"] = df.apply(recommend_allocation, axis=1)

# Save outputs
cluster_profile.to_csv("outputs/cluster_profiles.csv", index=False)
df.to_csv("outputs/store_clusters_with_recommendations.csv", index=False)

# Plot clusters
plt.figure(figsize=(10, 6))
for cluster_id in sorted(df["cluster"].unique()):
    subset = df[df["cluster"] == cluster_id]
    plt.scatter(subset["pc1"], subset["pc2"], label=f"Cluster {cluster_id}", alpha=0.7)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("Store Clusters")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/store_clusters.png")
plt.close()

# Plot cluster sales
sales_plot = cluster_profile.sort_values("avg_monthly_sales", ascending=True)

plt.figure(figsize=(10, 6))
plt.barh(sales_plot["cluster_name"], sales_plot["avg_monthly_sales"])
plt.xlabel("Average Monthly Sales")
plt.title("Average Monthly Sales by Cluster")
plt.tight_layout()
plt.savefig("outputs/cluster_sales_profile.png")
plt.close()

print("Store clustering complete.")
print(df[["store_id", "store_type", "cluster_name", "allocation_recommendation"]].head())
print("\nFiles created:")
print("- outputs/cluster_profiles.csv")
print("- outputs/store_clusters_with_recommendations.csv")
print("- outputs/store_clusters.png")
print("- outputs/cluster_sales_profile.png")