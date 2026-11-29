from final_project.city import City

rates = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}

# Prova 1: dos hosts ofereixen pel mateix pis -> només s'aprova una (la de més spread)
c = City(10, rates)
bids = [
    {"place_id": 5, "seller_id": 5, "buyer_id": 1, "spread": 100, "bid_price": 1000},
    {"place_id": 5, "seller_id": 5, "buyer_id": 2, "spread": 300, "bid_price": 1200},
]
ok = c.approve_bids(bids)
assert len(ok) == 1 and ok[0]["buyer_id"] == 2, ok
print("Prova 1 OK")

# Prova 2: el mateix comprador fa dues ofertes -> només s'aprova la de més spread
bids = [
    {"place_id": 5, "seller_id": 5, "buyer_id": 1, "spread": 100, "bid_price": 1000},
    {"place_id": 6, "seller_id": 6, "buyer_id": 1, "spread": 400, "bid_price": 1000},
]
ok = c.approve_bids(bids)
assert len(ok) == 1 and ok[0]["place_id"] == 6, ok
print("Prova 2 OK")

# Prova 3: execute_transactions mou diners i el pis
c.initialize()
c.step = 1
c.hosts[1].profits = 5000
c.execute_transactions([{"place_id": 5, "seller_id": 5, "buyer_id": 1, "spread": 2000, "bid_price": 5000}])
assert c.hosts[1].profits == 0
assert c.hosts[5].profits == 5000
assert 5 in c.hosts[1].assets and 5 not in c.hosts[5].assets
assert c.places[5].host_id == 1
assert c.places[5].price[1] == 5000
print("Prova 3 OK")
print("Totes les proves de City han passat")