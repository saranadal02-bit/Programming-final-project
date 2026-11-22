"""Classe Host: un propietari de pisos dins de la simulació."""


class Host:
    def __init__(self, host_id, place, city, funds=0):
        """Crea un host que comença amb un sol pis (place).

        host_id: identificador del host (igual al place_id inicial)
        place: el Place inicial del host
        city: la City on viu el host
        funds: diners inicials (per defecte 0)
        """
        self.host_id = host_id
        self.city = city
        self.area = place.area
        self.assets = {place.place_id}  # conjunt de place_id que posseeix
        self.profits = funds  # diners disponibles

    def update_profits(self):
        """Suma a profits la tarifa x ocupació de cada pis propi."""
        for place_id in self.assets:
            place = self.city.places[place_id]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Fa una oferta per cada pis veí dels seus pisos que no és seu.

        Només es fa l'oferta si profits >= ask_price.
        spread = profits - ask_price; bid_price = profits (tots els diners).
        """
        # Veïns de tots els meus pisos, sense repetits i sense els propis
        neighbour_ids = set()
        for place_id in self.assets:
            neighbour_ids.update(self.city.places[place_id].neighbours)
        neighbour_ids -= self.assets

        bids = []
        for neighbour_id in sorted(neighbour_ids):  # ordenat: resultat reproduïble
            place = self.city.places[neighbour_id]
            ask_price = list(place.price.values())[-1]  # últim preu de venda
            if self.profits >= ask_price:
                bids.append({
                    'place_id': place.place_id,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': self.profits,
                })
        return bids