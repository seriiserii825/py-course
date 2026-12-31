result = []
for col in range(1, 6):
    item = []
    for row in range(1, 6):
        item.append(col * row)
    result.append(item)

for line in result:
    print(line)

new_result = [[row * col for col in range(1, 6)] for row in range(1, 6)]

for line in new_result:
    print(line)

total = sum(number for line in result for number in line)
print(f"{total}: total")
