import math

date = (2026, 12, 29)
y, m, d = date

print(f"{d}.{m}.{y}")

scores = [50, 80, 65, 90, 75]
print(f"{scores}: scores")
first, *middle, last = scores
print(f"{first}: first")
print(f"{middle}: middle")
print(f"{last}: last")

cart = [("Хлеб", 12, 2), ("Молоко", 25, 1), ("Сыр", 90, 3)]

total = 0

for i in cart:
    name, price, quantity = i
    print(f"{name}: {price}")
    total += price * quantity

print(f"{total}: total")

names = ["Ann", "Bob", "Kate"]
print(f"{names}: names")
scores = [70, 95, 80]
print(f"{scores}: scores")

people = zip(scores, names)
print(f"{people}: people")

sorted_people = sorted(people)

for i in sorted_people:
    ball, name = i
    print(f"{ball} {name}")

points = [(3, 4), (1, 1), (6, 8)]
print(f"{points}: points")

new_coords = []
print(f"{new_coords}: new_coords")
for point in points:
    x, y = point
    distance = math.sqrt(x**2 + y**2)
    item = distance, x, y
    new_coords.append(item)
print(f"{new_coords}: new_coords")
sorted_coords = sorted(new_coords)
print(f"{sorted_coords}: sorted_coords")
