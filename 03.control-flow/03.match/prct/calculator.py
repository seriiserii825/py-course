import sys


a = int(input("a: "))
b = int(input("b: "))
sign = input("sign('+', '-', '*', '/')")

if sign not in ("+", "-", "*", "/"):
    print("enter sign")
    sys.exit()

match sign:
    case "+":
        print(f"{a} {sign} {b} = {a + b}")
    case "-":
        print(f"{a} {sign} {b} = {a - b}")
    case "*":
        print(f"{a} {sign} {b} = {a * b}")
    case "/" if b == 0:
        print("Cant divide to 0")
    case _:
        print(f"{a} {sign} {b} = {a / b}")
