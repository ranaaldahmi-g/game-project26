class Manager:
    def __init__(self):
        self.items = []

# Add an item to the list
    def add_item(self, item):
        item.check_price()
self.items.append(item)

# Show everything on the list
def show_items(self):
    if len(self.items) == 0:
        print("\nYour list is empty.")
return

print("\n========== YOUR ITEMS ==========")

for number, item in enumerate(self.items, 1):
    print(f"{number}. {item.display()}")