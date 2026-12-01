# Programming-final-project

## Data

- Dataset A: Barcelona (`bcn_listings.csv.gz`), Inside Airbnb, downloaded [FECHA — pedir a Valeria].
- Dataset B: Lisbon (`lisbon_listings.csv.gz`), Inside Airbnb, downloaded [FECHA — pedir a Valeria].

Raw data is not tracked by Git. To reproduce the analysis, place both files in `data/`.

## Part 1: Simulation

This part simulates an Airbnb-like housing market on a 10×10 grid split into 4 areas with different nightly rates. Each step is one month and the simulation runs for 180 steps: places get occupied, hosts collect their rent and bid for neighbouring places, and the market approves the bids with the highest spread.

**How to run:** activate the environment with `conda activate final-project` and run `python main.py` from the project root.

**Outputs:** `reports/graph1.png` (final wealth per host, sorted and coloured by area), and `reports/graph2_v0.png` / `reports/graph2_v1.png` (original vs. modified rule).

**Reproducibility:** `main.py` sets `random.seed(42)` once at the start, so every run gives exactly the same results. You can check it with `python tests/check_reproducibility.py`, which runs the simulation twice and compares the final wealth of every host.

## Part 2: Data analysis

This part compares how concentrated Airbnb listings are in two cities. We measure what share of all listings is held by the 10% of hosts with the most listings.

Dataset B covers the whole Lisbon metropolitan area (Sintra, Cascais, Oeiras and others), so it is filtered down to the 24 freguesias of the municipality of Lisbon. Without that filter we would be comparing a city with a region. After filtering, the two samples are comparable: 14,913 listings in Barcelona and 15,019 in Lisbon.

**How to run:** place the two `.csv.gz` files in `data/` and run every cell in `notebooks/part2.ipynb`. The first cell writes `data/clean_A.csv` and `data/clean_B.csv`; the analysis cell writes `reports/graph3.png`.

**Result:** the top 10% of
