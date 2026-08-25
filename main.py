# THE MANAGER APP
# Sneaker & Clothing Manager


# Add all the prices together
def total_price(self):
        if len(self.items) == 0:
            print("\nThere are no items to total.")
return

total = 0

for item in self.items:
    total += item.price

print(f"\nTotal value: ${total:.2f}")

# Add a new item while the program is running
def add_new_item(self):
    print("\nWhat kind of item do you want to add?")
print("1. Sneaker")
print("2. Clothing")

choice = input("Choose 1 or 2: ")

if choice == "1":
    name = input("Enter the sneaker name: ")

while True:
    try:
        price = float(input("Enter the price: "))
        if price < 0:
            print("Price cannot be negative.")
            continue
        break
    except ValueError:
        print("Please enter a number.")

while True:
    try:
        size = float(input("Enter the sneaker size: "))
break
    except ValueError:
print("Please enter a number.")

sneaker = Sneaker(name, price, size)
self.add_item(sneaker)

print("\nSneaker added!")

elif choice == "2":
name = input("Enter the clothing item: ")
brand = input("Enter the brand: ")

while True:
    try:
price = float(input("Enter the price: "))

if price < 0:
print("Price cannot be negative.")
continue

break
    except ValueError:
print("Please enter a number.")

clothing = Clothing(name, price, brand)
self.add_item(clothing)

print("\nClothing item added!")

else:
print("\nThat is not a valid choice.")

# The menu repeats until the user quits
    def run(self):
while True:
print("\n==============================")
print(" MANAGER APP")
print("==============================")
print("1. Show my items")
print("2. Add a new item")
print("3. Show total value")
print("4. Quit")

choice = input("\nChoose an option: ")

if choice == "1":
self.show_items()

elif choice == "2":
self.add_new_item()

elif choice == "3":
self.total_price()

elif choice == "4":
print("\nThanks for using the Manager App!")
break

else:
print("\nPlease choose 1, 2, 3, or 4.")


# ==========================================
# START WITH 5 OF EACH KIND
# ==========================================

manager = Manager()

# 5 sneakers
manager.add_item(Sneaker("Air Force 1", 120, 7))
manager.add_item(Sneaker("Air Jordan 1", 180, 7.5))
manager.add_item(Sneaker("Dunk Low", 115, 8))
manager.add_item(Sneaker("New Balance 550", 110, 7.5))
manager.add_item(Sneaker("Adidas Campus", 100, 8))

# 5 clothing items
manager.add_item(Clothing("Hoodie", 45, "Nike"))
manager.add_item(Clothing("T-Shirt", 25, "Adidas"))
manager.add_item(Clothing("Jeans", 60, "Levi's"))
manager.add_item(Clothing("Jacket", 80, "North Face"))
manager.add_item(Clothing("Sweatpants", 50, "Puma"))


# Start the app
manager.run()


