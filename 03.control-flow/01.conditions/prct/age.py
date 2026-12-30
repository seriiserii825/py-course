age = int(input("Age: "))
if age < 6:
    print("Free")
elif age >= 6 and age < 18:
    print("50")
elif age >= 18 and age < 65:
    print("100")
else:
    print("60")
