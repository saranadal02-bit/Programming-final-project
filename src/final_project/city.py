import pandas as pd
from final_project.place import Place
from final_project.host import Host


class City:
    def __init__(self, size, area_rates):
        # Basic city settings and empty lists that initialize() will fill
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.places = []
        self.hosts = []
        self.use_modified_rule = False

    def initialize(self):
        # Create the 100 places (id = row * size + col), each one owned by the host with the same id
        self.places = []
        for row in range(self.size):
            for col in range(self.size):
                place_id = row * self.size + col
                place = Place(place_id, place_id, self)
                self.places.append(place)

        # setup() runs once all places exist, since it needs the neighbours
        for place in self.places:
            place.setup()

        self.hosts = [Host(place.place_id, place, self) for place in self.places]

    def approve_bids(self, bids):
        if not bids:
            return []

        # Highest spread first; stable sort keeps ties in the same order every run
        df = pd.DataFrame(bids)
        df = df.sort_values("spread", ascending=False, kind="stable")

        # Approve a bid only if the buyer hasn't bought yet and the place isn't sold yet
        buyers_done = set()
        places_sold = set()
        approved = []
        for bid in df.to_dict("records"):
            if bid["buyer_id"] in buyers_done or bid["place_id"] in places_sold:
                continue
            approved.append(bid)
            buyers_done.add(bid["buyer_id"])
            places_sold.add(bid["place_id"])
        return approved

    def execute_transactions(self, transactions):
        # For each sale: money goes from buyer to seller, the place changes owner
        # and the new price is saved for this month
        for t in transactions:
            buyer = self.hosts[t["buyer_id"]]
            seller = self.hosts[t["seller_id"]]
            place = self.places[t["place_id"]]
            buyer.profits -= t["bid_price"]
            seller.profits += t["bid_price"]
            seller.assets.remove(place.place_id)
            buyer.assets.add(place.place_id)
            place.host_id = buyer.host_id
            place.price[self.step] = t["bid_price"]

    def clear_market(self):
        # 1. Collect all bids from property owners this month
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids())

        # 2. Filter bids if modified rule is active (keep max spread bid per buyer)
        if self.use_modified_rule:
            filtered_bids = {}
            for bid in bids:
                buyer = bid["buyer_id"]
                if (
                    buyer not in filtered_bids
                    or bid["spread"] > filtered_bids[buyer]["spread"]
                ):
                    filtered_bids[buyer] = bid
            bids = list(filtered_bids.values())

        # 3. Approve transactions based on competitive criteria
        approved_transactions = self.approve_bids(bids)

        # 4. Execute the approved purchases and sales
        if approved_transactions:
            self.execute_transactions(approved_transactions)

        # 5. Return the record of closed transactions
        return approved_transactions

    def iterate(self):
        # 1. Advance the calendar clock
        self.step += 1

        # 2. Tourists rent the properties
        for place in self.places:
            place.update_occupancy()

        # 3. Property owners collect their income
        for host in self.hosts:
            host.update_profits()

        # 4. Execute monthly real estate transactions
        return self.clear_market()
