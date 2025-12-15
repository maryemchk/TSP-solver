# src/tp3_tsp/examples.py

import numpy as np
from .data import TSPData
from itertools import permutations
from .solver import (
    tour_distance,
    capacity_profile,
    arrival_times_and_violations,
    is_time_feasible,
    tour_score,
)
def build_small_example() -> TSPData:
    # 5 villes (0 = dépôt)
    coords = np.array([
        [0.0, 0.0],   # ville 0
        [1.0, 0.0],   # ville 1
        [1.0, 1.0],   # ville 2
        [0.0, 1.0],   # ville 3
        [2.0, 0.0],   # ville 4
    ])

    demands = [0, 1, 1, 1, 2]
    time_windows = [
        (0.0, 100.0),  # dépôt 0 # ville 0
        (0.0, 20.0),   # ville 1
        (0.0, 20.0),   # ville 2
        (5.0, 25.0),   # ville 3
        (10.0, 30.0),  # ville 4
    ]

    forbidden = [(1, 4)]      # route 1–4 interdite 
    max_capacity = 3.0  #capacite maximale de vehicule
    max_distance_rest = 10.0 #distance maximale avant repos

    return TSPData(
        coords=coords,
        demands=demands,
        time_windows=time_windows,
        forbidden=forbidden,
        max_capacity=max_capacity,
        max_distance_rest=max_distance_rest,
    )
if __name__ == "__main__":
    data = build_small_example()

    best_tour = None
    best_score = float("inf")

    cities = [1, 2, 3, 4]

    for perm in permutations(cities):
        tour = list(perm)
        score = tour_score(data, tour)

        if score < best_score:
            best_score = score
            best_tour = tour

    tour = best_tour
    print("Meilleure tournée candidate :", tour)
    print("Score :", best_score)

    dist = tour_distance(data, tour)
    print("Distance tour :", dist)

    profile, cap_ok = capacity_profile(data, tour)
    print("Profil de capacité :", profile)
    print("Capacité respectée :", cap_ok)

    arrival_times, time_ok_list, total_time = arrival_times_and_violations(data, tour)
    print("Temps d'arrivée :", arrival_times)
    print("Fenêtres respectées :", time_ok_list)
    print("Temps total :", total_time)

    print(
        "Tournée valide (fenêtres + capacité) :",
        cap_ok and is_time_feasible(data, tour),
    )
