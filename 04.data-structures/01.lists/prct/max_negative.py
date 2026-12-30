items = [-3, -12, -6, -7]

max_negative = 0

for i in items:
    if i < max_negative:
        max_negative = i

print(f"{max_negative}: max_negative")
