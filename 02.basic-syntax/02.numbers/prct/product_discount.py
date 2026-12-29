price = 249.99
cents_price = round(price * 100)
count = 3
discount = 10
discount_price = (cents_price * discount) / 100
price_with_discount = cents_price - discount_price
total = round((price_with_discount * count) / 100, 2)

print(cents_price, discount_price, price_with_discount, total)
