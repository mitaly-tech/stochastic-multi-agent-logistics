import numpy as np
from sklearn.cluster import MiniBatchKMeans
from typing import List, Tuple, Dict

class SpatialDecomposition:
    def __init__(self, n_clusters: int = 50):
        """
        Decomposes large delivery networks into manageable sub-regions.
        Standard K-Means is O(N^2), but MiniBatch is O(N) - vital for 5,000 zones.
        """
        self.n_clusters = n_clusters
        self.model = MiniBatchKMeans(n_clusters=n_clusters, batch_size=100, random_state=42)

    def segment_zones(self, coordinates: np.ndarray) -> Dict[int, List[int]]:
        """
        Args:
            coordinates: A 2D array of [[lat, lon], ...]
        Returns:
            A mapping of Cluster_ID to a list of Zone_IDs.
        """
        # fit_predict assigns each zone to a cluster (0 through 49)
        labels = self.model.fit_predict(coordinates)
        
        clusters = {i: [] for i in range(self.n_clusters)}
        for zone_id, cluster_id in enumerate(labels):
            clusters[cluster_id].append(zone_id)
            
        return clusters

    def get_cluster_centroids(self):
        """Returns the 'hub' for each cluster to optimize inter-region routing."""
        return self.model.cluster_centers_