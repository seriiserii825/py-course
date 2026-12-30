menu = {"coffee": 30, "tea": 20, "sandwich": 55, "cake": 45}
print(f"{menu}: menu")

orders = [
    ("Ann", "coffee"),
    ("Bob", "tea"),
    ("Ann", "cake"),
    ("Kate", "coffee"),
    ("Bob", "pizza"),
    ("Ann", "coffee"),
    ("Kate", "sandwich"),
    ("Sarah", "cake"),
    ("Sarah", "cake"),
    ("Sarah", "cake"),
    ("Sarah", "cake"),
    ("Sarah", "cake"),
]

discounts = {"Ann": 10}
print(f"{discounts}: discounts")

print(f"{orders}: orders")

menu["tea"] = 25
menu["juice"] = 35
menu["pizza"] = 70

for key, value in menu.items():
    print(f"{key}: {value}")

not_in_menu = []
counted_menu = {}

for name, item in orders:
    if item not in menu:
        not_in_menu.append(item)
    else:
        counted_menu[item] = counted_menu.get(item, 0) + 1

print(f"Not in menu: {', '.join(not_in_menu)}")
print(f"{counted_menu}: counted_menu")

guest = {}

for name, item in orders:
    if item in menu:
        discount = 0
        have_discount = name in discounts
        price = menu[item]
        if have_discount:
            discount = discounts[name]
            discount_price = (menu[item] * discount) / 100
            price = price - discount_price
        guest[name] = guest.get(name, 0) + price

print(f"{guest}: guest")

revenue = sum(guest.values())
print(f"{revenue}: revenue")

guest_food = {}

unique_order_names = []
for name, menu_item in orders:
    if name not in guest_food:
        guest_food[name] = []
    if menu_item in menu:
        guest_food[name].append(menu_item)

print(f"{guest_food}: guest_food")

max_counted_menu = max(counted_menu.values())
print(f"{max_counted_menu}: max_counted_menu")

best_seller = ""

for key, value in counted_menu.items():
    if value == max_counted_menu:
        best_seller = key

print(f"Best seller:  {best_seller} {max_counted_menu}")

orders_values = []
for row in orders:
    name, menu_item = row
    orders_values.append(menu_item)

print(f"{orders_values}: order_values")

not_ordered = []

for key, value in menu.items():
    if key not in orders_values:
        not_ordered.append(key)

print(f"{', '.join(not_ordered)}: not_ordered")
