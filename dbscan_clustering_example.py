# dbscan_clustering_example.py
# Simple demonstration of DBSCAN for unsupervised defect pattern discovery
# (dummy 512-dim feature embeddings from detection model backbone)

from sklearn.cluster import DBSCAN
import numpy as np

# Simulate 100 detections with 512-dim features (in real use: from YOLO/ResNet layer)
np.random.seed(42)
n_samples = 100
n_features = 512
features = np.random.rand(n_samples, n_features)

# Apply DBSCAN (density-based, good for irregular defect clusters)
db = DBSCAN(eps=0.5, min_samples=5).fit(features)
labels = db.labels_

# Results
n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
n_noise = list(labels).count(-1)

print(f"Number of clusters found: {n_clusters}")
print(f"Number of noise points (outliers): {n_noise}")
print("Cluster labels:", labels)
