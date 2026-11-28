import os
import random
import matplotlib.pyplot as plt
from final_project.city import City

# 1. Semilla fija para asegurar la reproducibilidad (Módulo 4)
random.seed(42)

# 2. Configuración de tarifas por área (cuadrícula 10x10)
area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

# 3. Crear e inicializar la ciudad
city = City(size=10, area_rates=area_rates)
city.initialize()

# 4. Simulación de 180 meses (15 años)
for step in range(180):
    city.iterate()

# Crear directorio reports si no existe
os.makedirs("reports", exist_ok=True)

# =========================================================
# GRÁFICO 1: Distribución de Riqueza Final por Anfitrión
# =========================================================
hosts_wealth = []
for host in city.hosts:
    property_value = sum(
        list(city.places[pid].price.values())[-1]
        for pid in host.assets
    )
    total_wealth = host.profits + property_value
    hosts_wealth.append({
        "wealth": total_wealth,
        "area": host.area
    })

hosts_wealth.sort(key=lambda x: x["wealth"])

wealths = [h["wealth"] for h in hosts_wealth]
areas = [h["area"] for h in hosts_wealth]
color_map = {0: "#1f77b4", 1: "#ff7f0e", 2: "#2ca02c", 3: "#d62728"}
bar_colors = [color_map[a] for a in areas]

plt.figure(figsize=(10, 6))
plt.bar(range(len(wealths)), wealths, color=bar_colors, width=0.8)
plt.title("Distribución de Riqueza Final por Anfitrión (180 Meses)")
plt.xlabel("Anfitriones (ordenados de menor a mayor riqueza)")
plt.ylabel("Riqueza Total ($)")
plt.grid(axis="y", linestyle="--", alpha=0.5)

for area_id, color in color_map.items():
    plt.plot([], [], color=color, label=f"Área {area_id}", linewidth=6)
plt.legend(title="Área de origen")

plt.tight_layout()
plt.savefig("reports/graph1.png", dpi=150)
plt.close()

# =========================================================
# GRÁFICO 2: Evolución del Precio Medio por Área
# =========================================================
plt.figure(figsize=(10, 6))

for area_id, color in color_map.items():
    prices_per_step = []
    for step in range(180):
        # Corregido: city.places es una lista de objetos Place
        area_places = [p for p in city.places if p.area == area_id]
        step_prices = []
        for p in area_places:
            if isinstance(p.price, dict) and step in p.price:
                step_prices.append(p.price[step])
            elif isinstance(p.price, list) and step < len(p.price):
                step_prices.append(p.price[step])
        
        avg_price = sum(step_prices) / len(step_prices) if step_prices else 0
        prices_per_step.append(avg_price)
    
    plt.plot(range(180), prices_per_step, label=f"Área {area_id}", color=color, linewidth=2)

plt.title("Evolución del Precio Medio por Área (Regla Original)")
plt.xlabel("Mes / Paso")
plt.ylabel("Precio Medio ($)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(title="Área")

plt.tight_layout()
plt.savefig("reports/graph2_v1.png", dpi=150)
plt.close()

print("Simulación completada con éxito. Guardados reports/graph1.png y reports/graph2_v0.png")