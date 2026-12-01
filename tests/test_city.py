"""Quick tests for City.approve_bids and City.execute_transactions."""
from final_project.city import City

# price range per area, same as in the project config
rates = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}

# Test 1: two hosts bid for the same place -> only the highest spread is approved
c = City(10, rates)
bids = [
    {"place_id": 5, "seller_id": 5, "buyer_id": 1, "spread": 100, "bid_price": 1000},
    {"place_id": 5, "seller_id": 5, "buyer_id": 2, "spread": 300, "bid_price": 1200},
]
ok = c.approve_bids(bids)
assert len(ok) == 1 and ok[0]["buyer_id"] == 2, ok  # only buyer 2 should win
print("Prova 1 OK")

# Test 2: same buyer makes two bids -> only the highest spread is approved
bids = [
    {"place_id": 5, "seller_id": 5, "buyer_id": 1, "spread": 100, "bid_price": 1000},
    {"place_id": 6, "seller_id": 6, "buyer_id": 1, "spread": 400, "bid_price": 1000},
]
ok = c.approve_bids(bids)
assert len(ok) == 1 and ok[0]["place_id"] == 6, ok  # place 6 has the bigger spread
print("Prova 2 OK")

# Test 3: execute_transactions moves the money and the place
c.initialize()  # create places and hosts
c.step = 1
c.hosts[1].profits = 5000  # buyer has exactly the bid amount
c.execute_transactions([{"place_id": 5, "seller_id": 5, "buyer_id": 1, "spread": 2000, "bid_price": 5000}])
assert c.hosts[1].profits == 0  # buyer paid everything
assert c.hosts[5].profits == 5000  # seller got the money
assert 5 in c.hosts[1].assets and 5 not in c.hosts[5].assets  # place changed owner
assert c.places[5].host_id == 1  # place knows its new owner
assert c.places[5].price[1] == 5000  # sale price saved at step 1
print("Prova 3 OK")
print("Totes les proves de City han passat")