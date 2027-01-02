def double_all(numbers):
    for i in range(len(numbers)):
        numbers[i] *= 2
    return numbers


# def double_all(numbers):
#     return [i**2 for i in numbers]


new_numbers = [4, 3, 2]
print(f"{new_numbers}: new_numbers")
changed_numbers = double_all(new_numbers)
print(f"{changed_numbers}: changed_numbers")

print(f"{new_numbers}: new_numbers")
