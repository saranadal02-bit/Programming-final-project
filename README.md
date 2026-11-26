
## Part 1: Simulation

This part simulates an Airbnb-like housing market on a 10×10 grid split into 4 areas with different nightly rates. Each step is one month and the simulation runs for 180 steps: places get occupied, hosts collect their rent and bid for neighbouring places, and the market approves the bids with the highest spread.

**How to run:** activate the environment with `conda activate final-project` and run `python main.py` from the project root.

**Outputs:** `reports/graph1.png` (final wealth per host, sorted and coloured by area), and `reports/graph2_v0.png` / `reports/graph2_v1.png` (original vs. modified rule).

**Reproducibility:** `main.py` sets `random.seed(42)` once at the start, so every run gives exactly the same results. You can check it with `python tests/check_reproducibility.py`, which runs the simulation twice and compares the final wealth of every host.# Programming-final-project