# main.py — Task 02: K-Means Clustering on Mall Customers Dataset

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

print("=== Task 02: Customer Segmentation using K-Means ===\n")

# 1. Load dataset
print("1. Loading dataset...")
data = pd.read_csv("data/Mall_Customers.csv")
print(f"Dataset shape: {data.shape}")
print(data.head(), "\n")

# 2. Select features (Annual Income and Spending Score are most common for clustering)
print("2. Selecting features...")
X = data[["Annual Income (k$)", "Spending Score (1-100)"]]
print(f"Feature matrix shape: {X.shape}\n")

# 3. Determine optimal number of clusters using Elbow Method
print("3. Determining optimal clusters (Elbow Method)...")
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init="k-means++", random_state=42)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(range(1, 11), wcss, marker="o", linestyle="--")
plt.title("Elbow Method for Optimal k")
plt.xlabel("Number of clusters")
plt.ylabel("WCSS (Within-Cluster Sum of Squares)")
plt.savefig("elbow_task02.png")
plt.close()
print("Elbow plot saved as 'elbow_task02.png'\n")

# 3b. Evaluate clustering quality using Silhouette Scores
print("3b. Calculating silhouette scores...")
silhouette_scores = []
for k in range(2, 11):  # silhouette not defined for k=1
    kmeans = KMeans(n_clusters=k, init="k-means++", random_state=42)
    labels = kmeans.fit_predict(X)
    score = silhouette_score(X, labels)
    silhouette_scores.append(score)
    print(f"K={k}, Silhouette Score={score:.3f}")

plt.figure(figsize=(8, 5))
plt.plot(range(2, 11), silhouette_scores, marker="o", linestyle="--", color="green")
plt.title("Silhouette Scores for Different K")
plt.xlabel("Number of clusters (K)")
plt.ylabel("Silhouette Score")
plt.savefig("silhouette_task02.png")
plt.close()
print("Silhouette plot saved as 'silhouette_task02.png'\n")

# 4. Apply K-Means with chosen k (e.g., 5 clusters from elbow/silhouette method)
print("4. Applying K-Means clustering...")
kmeans = KMeans(n_clusters=5, init="k-means++", random_state=42)
y_kmeans = kmeans.fit_predict(X)

# 5. Add cluster labels to dataset
data["Cluster"] = y_kmeans

# 6. Visualize clusters
print("5. Visualizing clusters...")
plt.figure(figsize=(8, 6))
colors = ["red", "blue", "green", "cyan", "magenta"]

for i in range(5):
    plt.scatter(
        X.values[y_kmeans == i, 0],
        X.values[y_kmeans == i, 1],
        s=50,
        c=colors[i],
        label=f"Cluster {i+1}"
    )

# Plot centroids
plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1],
    s=200,
    c="yellow",
    marker="*",
    label="Centroids"
)

plt.title("Customer Segments (K-Means Clustering)")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.legend()
plt.savefig("clusters_task02.png")
plt.close()
print("Cluster visualization saved as 'clusters_task02.png'\n")

# 7. Save clustered dataset
data.to_csv("clustered_customers_task02.csv", index=False)
print("Clustered dataset saved as 'clustered_customers_task02.csv'\n")

print("🎉 Task 02 complete! Check 'elbow_task02.png', 'silhouette_task02.png', 'clusters_task02.png', and 'clustered_customers_task02.csv'")