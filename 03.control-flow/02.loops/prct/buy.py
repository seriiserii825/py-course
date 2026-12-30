items = ["bread", "milk"]
prices = [12, 25]

count = 1
total = 0

for i, p in zip(items, prices):
    print(f"{count}. {i}: {p}")
    count += 1
    total += p

print(f"Total: {total}")
