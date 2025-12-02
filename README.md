# SCT_ML_2 — Task 02: K-Means Clustering

## 📌 Project Overview
This project applies **K-Means clustering (unsupervised learning)** to the **Mall Customers dataset**.  
The goal is to segment customers into meaningful groups based on **Annual Income** and **Spending Score**, enabling targeted business strategies.

---

## 🎯 Technique
- **Algorithm:** K-Means clustering  
- **Learning Type:** Unsupervised (no predefined labels)  
- **Features Used:** Annual Income (k$), Spending Score (1–100)  
- **Evaluation Metrics:**  
  - **WCSS (Within-Cluster Sum of Squares):** Used in the Elbow Method to determine optimal K.  
  - **Silhouette Score:** Validates cluster separation and quality.  

---

## 📖 Importance
- **WCSS:** Measures compactness of clusters. The Elbow Method helps identify the optimal number of clusters by balancing accuracy and simplicity.  
- **Silhouette Score:** Confirms how well-separated clusters are. Higher scores indicate better-defined customer groups.  
- **Clustering:** Provides actionable insights for customer segmentation without requiring labeled data.  

---

## 🎯 Target
- Segment mall customers into distinct groups.  
- Provide business insights for **targeted marketing strategies**:
  - Premium customers (high income, high spending) → exclusive offers.  
  - Budget-conscious customers (high income, low spending) → loyalty programs.  
  - Value seekers (low income, high spending) → discounts.  
  - Minimal buyers (low income, low spending) → awareness campaigns.  
  - Balanced customers (middle income, average spending) → general promotions.  

---

## 📂 Outputs
- **`elbow_task02.png`** → Elbow Method plot showing optimal K.  
- **`silhouette_task02.png`** → Silhouette scores for different K values.  
- **`clusters_task02.png`** → Visualization of customer segments with centroids.  
- **`clustered_customers_task02.csv`** → Dataset with cluster labels.  

---

## 🚀 How to Run
1. Clone the repo:
   ```bash
   git clone https://github.com/ConquiMomo/SCT_ML_2.git
