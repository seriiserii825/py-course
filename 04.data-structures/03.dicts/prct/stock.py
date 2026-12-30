stock = {"bread": 5, "milk": 0, "sir": 2}
print(f"{stock}: stock")

for key, value in stock.items():
    if value == 0:
        print(f"{key}: key")

stock["sir"] -= 2
stock["milk"] += 10
print(f"{stock}: stock")

values = stock.values()
max_value = max(values)

for key, value in stock.items():
    if value == max_value:
        print(f"{key}, {value}")

sentence = "my favorite writer is my best friend"
print(f"{sentence}: sentence")

result = {}

for word in sentence.split():
    result[word] = result.get(word, 0) + 1

print(f"{result}: result")

for key, value in result.items():
    if value > 1:
        print(key, value)
