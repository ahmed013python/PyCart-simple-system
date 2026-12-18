#store menu
menu = ["milk", "eggs", "bread", "cheese", "butter"]

print("Welcome to the store! Here is our menu:")
#display menu items
for item in menu:
    print(item)
#prices for each item
prices = {"milk": 2.5, "eggs": 3.0, "bread": 1.5, "cheese": 4.0, "butter": 2.0}
choice = input("What would you like to buy? (type 'done' to finish): ")
cart = []

#add item to cart
if choice in menu:
    cart.append(choice)
    print(f"{choice} has been added to your cart.")

#display cart items 
print("Your cart contains:")
for item in cart:
    print(item)

#display total cost
total_cost = sum(prices[item] for item in cart)
print(f"Your total cost is: ${total_cost:.2f}")

