
"""Host class: an owner of places inside the simulation."""
 
 
class Host:
    def __init__(self, host_id, place, city, funds=0):
        """Create a host with a single place."""
        self.host_id = host_id
        self.city = city
        self.area = place.area  # area of its first place
        self.assets = {place.place_id}  # set of place_ids it owns
        self.profits = funds  # available money
 
    def update_profits(self):
        """Add this month's income."""
        for place_id in self.assets:
            place = self.city.places[place_id]  # look up the place in the city
            self.profits += place.rate * place.occupancy  # rate x days occupied
 
    def make_bids(self):
        """Make bids on neighbouring places."""
        # Neighbours of all my places, without duplicates and without my own
        neighbour_ids = set()  # set avoids repeated neighbours
        for place_id in self.assets:
            neighbour_ids.update(self.city.places[place_id].neighbours)
        neighbour_ids -= self.assets  # remove the ones I already own
 
        bids = []
        for neighbour_id in sorted(neighbour_ids):  # sorted: reproducible result
            place = self.city.places[neighbour_id]
            ask_price = list(place.price.values())[-1]  # last sale price
            if self.profits >= ask_price:  # only if I can afford it
                bids.append({
                    'place_id': place.place_id,
                    'seller_id': place.host_id,  # current owner
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': self.profits,  # offer all my money
                })
        return bids  # empty if I can't bid on anything
 