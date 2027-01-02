def is_even(x):
    return x % 2 == 0


print(f"{is_even(4)}: is_even(4)")


def average(array):
    array_len = len(array)
    if array_len:
        total = sum(array)
        return total / array_len
    return 0


print(f"{average([2, 4, 8])}: average([2,4,8])")
print(f"{average([])}: average([])")


def count_vowels(string):
    vowels = "aeiou"
    selected_vowels = ""
    for vowel in vowels:
        if vowel in string:
            selected_vowels += vowel
    return len(selected_vowels)


print(f'{count_vowels("is-even")}: count_vowels("is-even")')
print(f'{count_vowels("ptrd")}: count_vowels("ptrd")')
