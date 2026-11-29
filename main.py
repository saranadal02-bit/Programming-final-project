import random
import matplotlib.pyplot as plt
from final_project.city import City

AREA_RATES = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}


# Calculates the proportion of total properties owned by top 10% hosts
def top10_property_share(city):
    properties_per_host = {}
    for place in city.places:
        host_id = place.host_id
        properties_per_host[host_id] = (
            properties_per_host.get(host_id, 0) + 1
        )

    counts = sorted(properties_per_host.values(), reverse=True)
    n_top = max(1, round(0.10 * len(counts)))
    return sum(counts[:n_top]) / len(city.places)


# Runs 180-month simulation with fixed random seed for reproducibility
def run_simulation(use_modified_rule):
    random.seed(42)  # Fixed seed in both runs to isolate rule effect
    city = City(size=10, area_rates=AREA_RATES)
    city.use_modified_rule = use_modified_rule
    city.initialize()

    concentration_history = []
    for _ in range(180):
        city.iterate()
        concentration_history.append(top10_property_share(city))

    return city, concentration_history


# =========================================================
# 1. RUN BOTH SIMULATIONS (ORIGINAL & MODIFIED RULE)
# =========================================================
city_v0, concentration_v0 = run_simulation(use_modified_rule=False)
city_v1, concentration_v1 = run_simulation(use_modified_rule=True)

# =========================================================
# 2. GRAPH 1: Final Wealth Distribution by Host
# =========================================================
hosts_wealth = []
for host in city_v1.hosts:
    property_value = sum(
        list(city_v1.places[pid].price.values())[-1] for pid in host.assets
    )
    total_wealth = host.profits + property_value
    hosts_wealth.append({"wealth": total_wealth, "area": host.area})

hosts_wealth.sort(key=lambda x: x["wealth"])

wealths = [h["wealth"] for h in hosts_wealth]
areas = [h["area"] for h in hosts_wealth]
color_map = {0: "#1f77b4", 1: "#ff7f0e", 2: "#2ca02c", 3: "#d62728"}
bar_colors = [color_map[a] for a in areas]

plt.figure(figsize=(10, 6))
plt.bar(range(len(wealths)), wealths, color=bar_colors, width=0.8)
plt.title("Final Wealth Distribution by Host (180 Months)")
plt.xlabel("Hosts (Sorted by Wealth)")
plt.ylabel("Total Wealth ($)")
plt.grid(axis="y", linestyle="--", alpha=0.5)

for area_id, color in color_map.items():
    plt.plot([], [], color=color, label=f"Area {area_id}", linewidth=6)
plt.legend(title="Area of Origin")

plt.tight_layout()
plt.savefig("reports/graph1.png", dpi=150)
plt.close()

# =========================================================
# 3. GRAPH 2_v0: Property Concentration (Original Rule Only)
# =========================================================
plt.figure(figsize=(10, 6))
plt.plot(
    range(1, 181),
    concentration_v0,
    label="Original Rule",
    color="#1f77b4",
    linewidth=2,
)
plt.title("Property Concentration Evolution (Original Rule)")
plt.xlabel("Month")
plt.ylabel("Share of Properties Owned by Top 10% Hosts")
plt.ylim(0, 0.25)  # Zoom on Y-axis for clear visualization
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(title="Rule Version")

plt.tight_layout()
plt.savefig("reports/graph2_v0.png", dpi=150)
plt.close()

# =========================================================
# 4. GRAPH 2_v1: Property Concentration (Modified Rule Only)
# =========================================================
plt.figure(figsize=(10, 6))
plt.plot(
    range(1, 181),
    concentration_v1,
    label="Modified Rule",
    color="#ff7f0e",
    linewidth=2,
)
plt.title("Property Concentration Evolution (Modified Rule)")
plt.xlabel("Month")
plt.ylabel("Share of Properties Owned by Top 10% Hosts")
plt.ylim(0, 0.25)  # Zoom on Y-axis for clear visualization
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(title="Rule Version")

plt.tight_layout()
plt.savefig("reports/graph2_v1.png", dpi=150)
plt.close()

# =========================================================
# 5. GRAPH 2: Property Concentration Comparison (Both Rules)
# =========================================================
plt.figure(figsize=(10, 6))
plt.plot(
    range(1, 181),
    concentration_v0,
    label="Original Rule",
    color="#1f77b4",
    linewidth=2,
)
plt.plot(
    range(1, 181),
    concentration_v1,
    label="Modified Rule",
    color="#ff7f0e",
    linewidth=2,
)
plt.title("Property Concentration Evolution Comparison")
plt.xlabel("Month")
plt.ylabel("Share of Properties Owned by Top 10% Hosts")
plt.ylim(0, 0.25)  # Zoom on Y-axis to highlight divergence
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(title="Rule Version")

plt.tight_layout()
plt.savefig("reports/graph2.png", dpi=150)
plt.close()

print("Execution complete! All graphs saved in reports/")