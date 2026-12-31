numbers = [1, 2, 3, 4, 2, 3]
set_numbers = set(numbers)
print(f"{numbers}: numbers")
print(f"{set_numbers}: set_numbers")
print(len(set_numbers) != len(numbers))

unique_numbers = list(set_numbers)
print(f"{unique_numbers}: unique_numbers")

store = set()
print(f"{store}: store")
duplicated_numbers = set()
print(f"{duplicated_numbers}: duplicated_numbers")
for i in numbers:
    if i not in store:
        store.add(i)
    else:
        duplicated_numbers.add(i)

print(f"{duplicated_numbers}: duplicated_numbers")
