from itertools import permutations
from typing import List, Tuple
from .data import TSPData

BIG_PENALTY = 10_000.0

def tour_distance( data: TSPData, tour:List[int]) -> float:
    """ Distance totale : depot (0) -> villes de tour  -> 0 """
    dist = 0.0
    current =0 
    for city in tour:
        dist += data.dist_matrix[current, city]
        current = city
    dist += data.dist_matrix[current, 0]  # retour au dépôt
    return dist


def nearest_neighbor_tour_with_capacity(data: TSPData) -> List[int]:
    """
    Construit une tournée en allant toujours vers la ville non visitée
    la plus proche, à condition que sa demande ne fasse pas dépasser
    la capacité maximale du véhicule.
    """
    n = data.n
    unvisited = set(range(1, n))  # on ignore 0 (dépôt)
    tour: List[int] = []
    current_city = 0
    current_capacity = 0.0

    while unvisited:
        # candidats qui respectent la capacité
        feasible = [
            j for j in unvisited
            if current_capacity + data.demands[j] <= data.max_capacity
        ]

        if not feasible:
            # plus aucune ville faisable sans dépasser la capacité
            break

        # parmi les villes faisables, on prend la plus proche
        next_city = min(
            feasible,
            key=lambda j: data.dist_matrix[current_city, j]
        )

        tour.append(next_city)
        unvisited.remove(next_city)
        current_capacity += data.demands[next_city]
        current_city = next_city

    return tour

def capacity_profile(data: TSPData, tour: List[int]):
    profile = []
    current_capacity = 0.0
    ok = True

    for city in tour:
        current_capacity += float(data.demands[city])  # conversion explicite
        profile.append(float(current_capacity))

        if current_capacity > data.max_capacity:
            ok = False

    return profile, ok

def arrival_times_and_violations(
    data: TSPData,
    tour: List[int],
) -> tuple[List[float], List[bool], float]:
    """
    Calcule les temps d'arrivée aux villes de `tour` (en partant du dépôt 0)
    et indique si chaque arrivée respecte la fenêtre temporelle.
    Hypothèse : vitesse = 1, donc temps = distance.
    """
    current_time = 0.0
    current_city = 0

    arrival_times: List[float] = []
    ok: List[bool] = []

    for city in tour:
        # temps pour aller de current_city à city
        travel = float(data.dist_matrix[current_city, city])
        current_time += travel

        open_t, close_t = data.time_windows[city]
        is_ok = (open_t <= current_time <= close_t)

        arrival_times.append(current_time)
        ok.append(is_ok)

        current_city = city

    # retour au dépôt pour avoir le temps total
    current_time += float(data.dist_matrix[current_city, 0])
    total_time = current_time

    return arrival_times, ok, total_time

def is_time_feasible(data: TSPData, tour: List[int]) -> bool:
    """Retourne True si toutes les fenêtres temporelles sont respectées."""
    arrival_times, ok, total_time = arrival_times_and_violations(data, tour)
    return all(ok)



def tour_score(data: TSPData, tour: List[int]) -> float:
    """
    Score à MINIMISER.
    - Si capacité ou fenêtres violées -> distance + grosse pénalité.
    - Sinon -> juste distance totale.
    """
    dist = tour_distance(data, tour)

    profile, cap_ok = capacity_profile(data, tour)
    time_ok = is_time_feasible(data, tour)

    penalty = 0.0
    if not cap_ok:
        penalty += BIG_PENALTY
    if not time_ok:
        penalty += BIG_PENALTY

    return dist + penalty