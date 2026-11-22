class City:
    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.places = []
        self.hosts = []

    def initialize(self):
        pass

    def approve_bids(self, bids):
        return []

    def execute_transactions(self, transactions):
        pass

    def clear_market(self):
        # 1. Create an empty list for all bids made this month
        bids = []

        # 2. Collect bids from each property owner
        for host in self.hosts:
            bids.extend(host.make_bids())

        # 3. Filter and approve valid bids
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