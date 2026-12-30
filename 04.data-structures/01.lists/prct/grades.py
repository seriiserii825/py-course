grades = [8, 10, 6, 9, 7]
print(grades)

min_n = min(grades)
print(f"min: {min_n:.1f}")

max_n = max(grades)
print(f"max: {max_n:.1f}")

avg = sum(grades) / len(grades)
print(f"avg: {avg:.1f}")

grades.sort()
print(f"sorted: {grades}")

print(grades[-3:])
