a = int(input("a: "))
b = int(input("b: "))
sign = input("Sigh('+', '-', '*', '/'): ")

if sign != "+" and sign != "-" and sign != "*" and sign != "/":
    print("Sign invalid")
elif b == 0:
    print("Can't divide to 0")
elif sign == "+":
    print(f"{a} {sign} {b} = {a + b}")
elif sign == "-":
    print(f"{a} {sign} {b} = {a - b}")
elif sign == "*":
    print(f"{a} {sign} {b} = {a * b}")
elif sign == "/":
    print(f"{a} {sign} {b} = {a / b}")
