"""Check that the simulation is reproducible: two runs with seed 42
must yield the exact same wealth for each host."""

import random
from final_project.city import City

SIZE = 10
AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}
STEPS = 180


def run_simulation():
    random.seed(42)
    city = City(SIZE, AREA_RATES)
    city.initialize()
    for _ in range(STEPS):
        city.iterate()

    wealth = []
    for host in city.hosts:
        value = host.profits
        for place_id in host.assets:
            place = city.places[place_id]
            value += place.price[max(place.price)]  # last property price
        wealth.append(value)
    return wealth


first = run_simulation()
second = run_simulation()

if first == second:
    print("Reproducible: both runs yield the exact same wealth for all", len(first), "hosts.")
else:
    diffs = [i for i in range(len(first)) if first[i] != second[i]]
    print("NOT reproducible:", len(diffs), "hosts have different wealth. Example host:", diffs[0])