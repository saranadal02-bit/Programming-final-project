from final_project.place import Place
from final_project.host import Host
class City:
    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.places = []
        self.hosts = []

    def initialize(self):
        self.places = []
        for row in range(self.size):
            for col in range(self.size):
                place_id = row * self.size + col
                place = Place(place_id, place_id, self)
                self.places.append(place)

        for place in self.places:
            place.setup()

        self.hosts = [Host(place.place_id, place, self) for place in self.places]

    def approve_bids(self, bids):
        return []

    def execute_transactions(self, transactions):
        pass

    def clear_market(self):
        return []

    def iterate(self):
        return []