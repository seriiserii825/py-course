prices = [100, 250, 40, 900]
print(f"{prices}: prices")
discount_prices = [(price - (price * 10) / 100) for price in prices]
print(f"{discount_prices}: discount_prices")

discount_prices_with_check = [
    (price - (price * 10) / 100) for price in prices if price >= 200
]

print(f"{discount_prices_with_check}: discount_prices_with_check")

have_max_price = any(price > 500 for price in prices)
print(f"{have_max_price}: have_max_price")

all_prices_positive = all(price > 0 for price in prices)
print(f"{all_prices_positive}: all_prices_positive")
