# TP3: TSP Solver with Constraints

A Python solver for the Traveling Salesman Problem (TSP) with vehicle capacity, time windows, and distance-based rest constraints.

## Features

- **Nearest Neighbor Heuristic** with capacity constraints
- **Time Window Validation** (hard constraints)
- **Capacity Profile Tracking** to monitor vehicle load
- **Permutation Search** to find optimal feasible tours

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/tp3_tsp.git
cd tp3_tsp
poetry install
````
Usage
Run the example solver:

````bash
poetry run python -m tp3_tsp.examples
````
Output shows:

Best tour found

Distance, capacity profile, arrival times

Feasibility status (valid/invalid)

```bash
Project Structure
text
src/tp3_tsp/
├── data.py          # TSP data model (coordinates, demands, windows)
├── solver.py        # Heuristics & constraint checking functions
├── examples.py      # Example usage & permutation search
└── __init__.py
Constraints
Capacity: Vehicle max load = 3.0
````
Time Windows: Each city has time interval [open, close]

Forbidden Routes: Some routes are blocked (e.g., 1→4)

Current Status
✅ Capacity constraint implemented

✅ Time window validation (hard constraint)

⚠️ No feasible tour exists for current data (constraints too tight)

Notes
With current parameters, no permutation satisfies both capacity and time constraints simultaneously. This is documented in the analysis.

Maryem Chakroun
