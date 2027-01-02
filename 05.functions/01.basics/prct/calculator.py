def calculate(a: int, b: int, sign: str) -> int | float | str:
    """calculate int a,b and sign as string '+-*/'"""
    match sign:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/" if b == 0:
            return "can't divide by 0"
        case "/":
            return a / b
        case _:
            return "wrong sign"


a = int(input("a: "))
b = int(input("b: "))
sign = input("sign '+-*/': ")

result = calculate(a, b, sign)
print(f"{result}: result")
