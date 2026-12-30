results = [
    ("Ann", "Red", 83, 81, 80, 84),
    ("Bob", "Blue", 85, 79, 82, 80),
    ("Kate", "Red", 80, 82, 81, 83),
    ("Tom", "Green", 90, 78, 88, 91),
    ("Eva", "Blue", 84, 84, 83, 85),
]

result_data = []
fast_circle = 1000000
fast_circle_data = []

for index, row in enumerate(results):
    name, team, *data = row
    total = sum(data)
    best = max(data)
    fast_circle = min(fast_circle, min(data))
    data = name, index + 1, fast_circle
    fast_circle_data.append(data)
    print(f"{name}, total: {total}, best: {best}")

    item = (total, name, best)
    result_data.append(item)

result_data = sorted(result_data)
leader_total, *_ = result_data[0]

for index, row in enumerate(result_data):
    total, name, best = row
    time = total - leader_total
    print(f"{index + 1}. {name} {total} +{time}, best circle {best}")

name, circle, fast_circle = fast_circle_data[0]
print(f"{name}, circle {circle}, {fast_circle} seconds")

# print(f"{name} time: {best} seconds")
