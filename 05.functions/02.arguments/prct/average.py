def average(*numbers):
    return sum(numbers) / len(numbers)


print(f"{average(1, 2, 3, 4, 5, 6)}: average(1,2,3,4,5,6)")
print(f"{average(8, 3, 4, 4)}: average(8, 3, 4, 4)")
print(f"{average(*[4, 8, 9])}: average(*[4,8,9])")
