class Item:
    def __init__(self, name, price):
     self.name = name
self.price = price

# Encapsulation: prevents a negative price
def check_price(self):
    if self.price < 0:
        self.price = 0

    def display(self):
        return f"{self.name} - ${self.price:.2f}"