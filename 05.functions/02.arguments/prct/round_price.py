def round_price(price: float, *, digits=2, currency="MDL") -> str:
    return f"{price:.{digits}f} {currency}"


print(round_price(22))
print(round_price(55, digits=3))
print(round_price(34, digits=1, currency="EUR"))
