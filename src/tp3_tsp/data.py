# src/tp3_tsp/data.py

import numpy as np
from scipy.spatial.distance import pdist, squareform
from typing import List, Tuple

INF = 10**9  # "distance" très grande pour routes interdites

class TSPData:
    def __init__(
        self,
        coords: np.ndarray,                      # shape (n, 2)
        demands: List[float],                   # taille n
        time_windows: List[Tuple[float, float]],# taille n
        forbidden: List[Tuple[int, int]],       # liste de paires (i, j)
        max_capacity: float,
        max_distance_rest: float
    ):
        self.n = len(coords)
        self.coords = coords
        self.demands = np.array(demands, dtype=float)
        self.time_windows = time_windows
        self.forbidden = forbidden
        self.max_capacity = max_capacity
        self.max_distance_rest = max_distance_rest

        # matrice de distances euclidiennes
        dists = squareform(pdist(coords, metric="euclidean"))
        self.dist_matrix = self._mask_forbidden(dists, forbidden)

    def _mask_forbidden(
        self,
        dists: np.ndarray,
        forbidden: List[Tuple[int, int]]
    ) -> np.ndarray:
        dists_forbidden = dists.copy()
        for i, j in forbidden:
            dists_forbidden[i, j] = INF
            dists_forbidden[j, i] = INF
        return dists_forbidden
