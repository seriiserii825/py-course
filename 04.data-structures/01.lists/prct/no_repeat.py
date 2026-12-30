items = ["a", "b", "a", "c", "b"]
unique = []

print(f"items, {items}")

for i in items:
    if i not in unique:
        unique.append(i)

print(f"unique, {unique}")
