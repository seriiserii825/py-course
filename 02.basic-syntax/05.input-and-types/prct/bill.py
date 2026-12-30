sum = int(input("Sum: "))
percent = float(input("Percent: "))
count = int(input("Count: "))

total = sum + (sum * percent) / 100
sum_by_person = total / count

print(f"Total: {total:.2f}")
print(f"By person: {sum_by_person:.2f}")
