# Programming Final Project

## Group Members

- **Leo:** Leo Nuñez Serra (`@lnunezserra`)
- **Valeria:** Valeria Sanchez Riba (`@valeriasanchez02`)
- **Sara:** Sara Nadal Sarabia (`@saranadal02-bit`)
- **Carles:** Carles Salvadó Carbonell (`@casaca22`)

---

## Setup and Execution

To set up the environment and run the project from scratch, execute the following commands in your terminal:

```bash
# 1. Create and activate the conda environment
conda env create -f environment.yml
conda activate final-project

# 2. Install the local package in editable mode
pip install -e .

# 3. Run the algorithmic simulation
python main.py
```

To run the unit test suite and the reproducibility check:

```bash
python -m pytest
python tests/check_reproducibility.py
```
*(Alternatively, you can run individual test files directly: `python tests/test_place.py` and `python tests/test_city.py`)*

---

## Data

- **Dataset A:** Barcelona (`bcn_listings.csv.gz`), Inside Airbnb (downloaded 26 November 2026)
- **Dataset B:** Lisbon (`lisbon_listings.csv.gz`), Inside Airbnb (downloaded 26 November 2026)

> **Note:** Raw data files (`.csv` and `.gz`) are excluded from version control via `.gitignore` and stored locally in `data/`. To reproduce Part 2, place both files in `data/`.

---

## Part 1: Algorithmic Simulation

This part simulates an Airbnb-like housing market on a 10×10 grid split into 4 areas with different nightly rates across 180 steps (months).

### Simulation Mechanics & Rule Modification
- **Core Engine:** Places generate monthly revenue based on occupancy, hosts collect profits and bid for neighbouring properties, and market clearing executes valid transactions based on bid spreads.
- **Rule Change:** Compares the baseline market clearing rule with a modified rule that limits each buyer to its single highest-spread bid per month (`use_modified_rule = True` in `City`).
- **Reproducibility:** Fully reproducible using `random.seed(42)` at the start of execution. `tests/check_reproducibility.py` runs the simulation twice and verifies that every host ends with identical wealth.

### Visualizations & Graph Explanation
- **Graph 1 (`reports/graph1.png`):** A vertical bar chart representing final host wealth after 180 months, sorted from smallest to largest wealth and color-coded by each host's area of origin.
- **Graph 2 Files (`reports/graph2_v0.png`, `reports/graph2_v1.png`, and `reports/graph2.png`):**
  - `graph2_v0.png`: Tracks property concentration under the baseline clearing rule (`v0`).
  - `graph2_v1.png`: Tracks the same metric under the modified single-bid clearing rule (`v1`).
  - `graph2.png`: The combined comparative graph plotting both `v0` and `v1` on the same axis. Concentration forms in the first thirty months and the market then stops trading, so the two rules only diverge at month 145, ending at 12% instead of 15%.

---

## Part 2: Empirical Data Analysis

### Research Question & Rationale
- **Core Question:** *Does short-term rental property ownership concentrate among a small percentage of top hosts, and how does this concentration vary across cities and room types?*
- **Research Scope:** We conduct a comparative empirical investigation between Barcelona and Lisbon using real-world Inside Airbnb listing datasets.

### Data Cleaning & Variable Selection
- **Data Selection:** Filtered raw listing fields to extract key variables: `host_id`, `room_type`, `price`, and `neighbourhood_cleansed`.
- **Geographic Comparability:** Lisbon listings were filtered specifically to the 24 *freguesias* of the central municipality to ensure spatial and sample size comparability with Barcelona (14,913 listings in Barcelona vs. 15,019 in Lisbon).
- **How to run:** Place the two `.csv.gz` files in `data/` and run every cell in `notebooks/part2.ipynb`.

### Visualization & Main Findings
- **Graph 3 (`reports/graph3.png`):** Comparative visualization showing the percentage of total listings controlled by the top 10% of hosts across room types.
- **Key Findings:**
  1. The top 10% of hosts control **59% of listings in Barcelona** and **51% in Lisbon**, confirming strong market concentration in both cities.
  2. Concentration is highest for *Entire home/apt* (62% in Barcelona vs. 50% in Lisbon), which constitutes the main market segment in both destinations. For *Private rooms* the gap is much smaller (49% vs. 45%).
  3. *Hotel rooms* and *Shared rooms* show lower concentration, but represent small sample sizes (fewer than 100 listings each) and should be interpreted with caution.

---

## How We Worked (Git Workflow)

Every task was developed on dedicated feature branches and merged via Pull Requests with mandatory peer reviews:
- `part1` branch for the algorithmic simulation mechanics and visual outputs.
- `part2` branch for the empirical data analysis and notebook integration.
- `fix/tests-and-cleanup` branch for test suite refactoring and repo structure cleanup.
- All feature branches were reviewed and merged into `main` at project milestones.

---

## Presentation

The final three-slide presentation is stored in `reports/presentation.pdf`:
- **Slide 1:** Baseline simulation mechanics and original market evolution (`graph2_v0.png`).
- **Slide 2:** Explanation of the market clearing rule change (code comparison), supported by `graph2_v1.png` and the combined comparison plot `graph2.png`.
- **Slide 3:** Empirical findings on host concentration in Barcelona vs. Lisbon (`graph3.png`).
