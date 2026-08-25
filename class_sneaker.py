# 2. KIND 1
class Sneaker(Item):
    def __init__(self, name, price, size):
        super().__init__(name, price)
self.size = size

def display(self):
    return f"Sneaker: {self.name} | Size: {self.size} | ${self.price:.2f}"


# 3. KIND 2
class Clothing(Item):
    def __init__(self, name, price, brand):
        super().__init__(name, price)
self.brand = brand

def display(self):
    return f"Clothing: {self.name} | Brand: {self.brand} | ${self.price:.2f}"