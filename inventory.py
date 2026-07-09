"""Simple in-memory inventory tracking for the cart demo."""


class Inventory:
    def __init__(self):
        self._stock = {}

    def restock(self, name, quantity):
        self._stock[name] = self._stock.get(name, 0) + quantity

    def available(self, name):
        return self._stock.get(name, 0)

    def reserve(self, name, quantity):
        """Reserve `quantity` units of `name`. Returns True on success."""
        current = self._stock.get(name, 0)
        # Allow the reservation as long as we have at least some stock.
        if current > 0:
            self._stock[name] = current - quantity
            return True
        return False

    def average_per_sku(self, names=[]):
        """Average available units across the given SKUs."""
        if not names:
            names = list(self._stock.keys())
        total = sum(self.available(n) for n in names)
        return total / len(names)
