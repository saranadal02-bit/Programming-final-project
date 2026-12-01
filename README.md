# Programming-final-project

## 👥 Group Members

* **Leo:** Leo Nuñez Serra (`@lnunezserra`)
* **Valeria:** Valeria Sanchez Riba (`@valeriasanchez02`)
* **Sara:** Sara Nadal Sarabia (`@saranadal02-bit`)
* **Carles:** Carles Salvadó Carbonell (`@casaca22`)

## 🛠️ Setup and Execution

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

To run the tests and the reproducibility check:

```bash
python tests/test_place.py
python tests/test_city.py
python tests/check_reproducibility.py
```

## 📁 Data

* **Dataset A:** Barcelona (`bcn_listings.csv.gz`), Inside Airbnb (downloaded 26 November 2026)
* **Dataset B:** Lisbon (`lisbon_listings.csv.gz`), Inside Airbnb (downloaded 26 November 2026)

> **Note:** Raw data files (`.csv` and `.gz`) are excluded from version control via `.gitignore` and stored locally in `data/`. To reproduce Part 2, place both files in `data/`.

## 🏙️ Part 1: Algorithmic Simulation

This part simulates an Airbnb-like housing market on a 10×10 grid split into 4 areas with different nightly rates across 180 steps (months).

* **Simulation Mechanics:** places generate monthly revenue based on occupancy, hosts collect profits and bid for neighbouring properties, and market clearing executes valid transactions based on bid spreads.
* **Rule Modification:** compares the baseline clearing rule with a modified rule that limits each buyer to its single highest-spread bid per month (`use_modified_rule = True` in `City`). Fewer sales go through, so prices rise more slowly.
* **Reproducibility:** fully reproducible using `random.seed(42)` at the start of execution. `tests/check_reproducibility.py` runs the simulation twice and checks that every host ends with exactly the same wealth.
* **Outputs Generated:** `reports/graph1.png` (final host wealth distribution) and `reports/graph2_v0.png` / `reports/graph2_v1.png` (average sale price evolution with the original vs. the modified rule).

## 📈 Part 2: Empirical Data Analysis

This part compares host concentration between the Barcelona and Lisbon datasets from Inside Airbnb.

* **Research Question:** does property ownership concentrate among a small percentage of top hosts in short-term rental markets?
* **Data Preparation:** Lisbon listings are filtered to the 24 freguesias of the municipality to ensure geographic comparability with Barcelona. After filtering, the two samples are comparable: 14,913 listings in Barcelona and 15,019 in Lisbon.
* **How to run:** place the two `.csv.gz` files in `data/` and run every cell in `notebooks/part2.ipynb`.
* **Outputs Generated:** `reports/graph3.png`, illustrating the proportion of total listings controlled by top hosts across room types.
* **Result:** the top 10% of hosts hold **59% of listings in Barcelona** and **51% in Lisbon**, so in both cities a small group of hosts controls about half of the market, and Barcelona is more concentrated. The gap is largest for entire homes (62% vs. 50%), the main listing type in both cities, and smaller for private rooms (49% vs. 45%). Hotel rooms and shared rooms show lower concentration, but they are very small samples (fewer than 100 listings each), so they should be read with caution.

## 🔀 How We Worked

Every task was developed on its own branch and merged through a Pull Request reviewed by another team member: `part1` for the simulation and `part2` for the data analysis, both merged into `main` at the end. Nobody pushed directly to `main`.

## 🎤 Presentation

The three slides are in `reports/presentation.pdf`.