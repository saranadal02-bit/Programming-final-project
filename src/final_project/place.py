"""Place: one listing (one grid cell) in the city."""
import random


class Place:
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city
        self.neighbours = []
        self.area = None
        self.rate = None
        self.price = {}
        self.occupancy = 0

    def setup(self):
        """Configure neighbours, area, rate and initial price."""
        size = self.city.size
        row, col = divmod(self.place_id, size)

        # The eight surrounding cells that exist inside the grid.
        self.neighbours = [
            (row + dr) * size + (col + dc)
            for dr in (-1, 0, 1)
            for dc in (-1, 0, 1)
            if (dr, dc) != (0, 0)
            and 0 <= row + dr < size
            and 0 <= col + dc < size
        ]

        # 0 = bottom-left, 1 = bottom-right, 2 = top-left, 3 = top-right
        half = size // 2
        bottom = row < half
        right = col >= half
        self.area = (0 if bottom else 2) + (1 if right else 0)

        low, high = self.city.area_rates[self.area]
        self.rate = random.uniform(low, high)
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        """Above the area's average rate: 5-15 days. Otherwise: 10-20 days."""
        area_rates = [p.rate for p in self.city.places if p.area == self.area]
        area_mean = sum(area_rates) / len(area_rates)

        if self.rate > area_mean:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)
            