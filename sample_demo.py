from models import FoodItem, Menu, Order, Customer

# Sample food items
spicy_burger = FoodItem("Spicy Burger", 8.50, "Mains", 4.5)
large_soda = FoodItem("Large Soda", 2.00, "Drinks", 3.8)
water = FoodItem("Water", 1.00, "Drinks", 4.0)
ice_cream = FoodItem("Ice Cream", 3.25, "Desserts", 4.8)

# Full menu
menu = Menu([spicy_burger, large_soda, water, ice_cream])

# A customer and an order they place
order = Order([spicy_burger, large_soda])
customer = Customer("Mo", [order])

# Show it working
print("Menu - Drinks:", [item.name for item in menu.filter_by_category("Drinks")])
print("Order total:", order.compute_total())
print(f"{customer.name} is a returning user:", customer.is_returning_user())