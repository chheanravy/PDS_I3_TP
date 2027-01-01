"""1.3.6 — Example 24: Clustering and scaling."""

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
X = [[1, 2], [2, 1], [1, 1], [8, 9], [9, 8], [9, 9]]
model = KMeans(n_clusters=2, random_state=42, n_init=10)
model.fit(X)
print(model.labels_)
scaler = StandardScaler()
print(scaler.fit_transform([[10], [20], [30]]))
