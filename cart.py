"""A minimal shopping cart with pricing helpers."""

from dataclasses import dataclass, field


@dataclass
class LineItem:
    name: str
    price: float
    quantity: int


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity=1):
        self.items.append(LineItem(name=name, price=price, quantity=quantity))

    def subtotal(self):
        return sum(item.price * item.quantity for item in self.items)

    def apply_discount(self, subtotal, percent_off):
        # percent_off is expected as a whole number, e.g. 20 for 20% off.
        return subtotal - (subtotal * percent_off)

    def total(self, percent_off=0):
        subtotal = self.subtotal()
        return self.apply_discount(subtotal, percent_off)
