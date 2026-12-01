import random
import sys
from pathlib import Path

# Make the src/ folder importable so the tests can run without installing the package
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from final_project.place import Place  # noqa: E402

AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}


class FakeCity:
    # Minimal city with only what Place needs: a 10x10 grid of places, already set up
    def __init__(self, size=10):
        self.size = size
        self.area_rates = AREA_RATES
        self.places = []
        for pid in range(size * size):
            self.places.append(Place(pid, pid, self))
        for p in self.places:
            p.setup()


def test_neighbours():
    # Corners have 3 neighbours, edges 5 and inner cells 8
    city = FakeCity()
    assert len(city.places[0].neighbours) == 3    # corner
    assert len(city.places[5].neighbours) == 5    # bottom edge
    assert len(city.places[55].neighbours) == 8   # centre
    assert set(city.places[55].neighbours) == {44, 45, 46, 54, 56, 64, 65, 66}


def test_areas_and_rates():
    # Each area has 25 places, every rate is inside its area's range
    # and the starting price is 900 times the rate
    random.seed(42)
    city = FakeCity()
    counts = {a: 0 for a in range(4)}
    for p in city.places:
        counts[p.area] += 1
        low, high = AREA_RATES[p.area]
        assert low <= p.rate <= high
        assert p.price == {0: 900 * p.rate}
    assert counts == {0: 25, 1: 25, 2: 25, 3: 25}

    # The four corners fall in the right area
    assert city.places[0].area == 0    # bottom-left
    assert city.places[9].area == 1    # bottom-right
    assert city.places[90].area == 2   # top-left
    assert city.places[99].area == 3   # top-right


def test_occupancy_ranges():
    # Places pricier than their area's average get 5-15 days, the rest 10-20 days
    random.seed(42)
    city = FakeCity()
    for p in city.places:
        p.update_occupancy()
        area_mean = sum(q.rate for q in city.places if q.area == p.area) / 25
        if p.rate > area_mean:
            assert 5 <= p.occupancy <= 15
        else:
            assert 10 <= p.occupancy <= 20


if __name__ == "__main__":
    # Run all the tests when the file is executed directly
    test_neighbours()
    test_areas_and_rates()
    test_occupancy_ranges()
    print("all Place tests passed")