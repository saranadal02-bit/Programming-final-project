import pandas as pd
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
        if not bids:
            return []
        df = pd.DataFrame(bids)
        df = df.sort_values("spread", ascending=False, kind="stable")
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
        # 1. Create an empty list for all bids made this month
        bids = []

        # 2. Collect bids from each property owner
        for host in self.hosts:
            bids.extend(host.make_bids())

        # =========================================================
        # 3. ORIGINAL RULE (Comentada con #):
        # approved_transactions = self.approve_bids(bids)
        # =========================================================

        # 3. MODIFIED RULE: Filter bids so each buyer keeps only the bid with highest spread
        filtered_bids = {}
        for bid in bids:
            buyer = bid['buyer_id']
            if buyer not in filtered_bids or bid['spread'] > filtered_bids[buyer]['spread']:
                filtered_bids[buyer] = bid
        bids_to_approve = list(filtered_bids.values())

        # Approve only the filtered bids
        approved_transactions = self.approve_bids(bids_to_approve)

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