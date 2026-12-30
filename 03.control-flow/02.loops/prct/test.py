for i in range(2, 10, 3):
    print(i)
print(3 * "===")
for i in range(5):
    if i == 1:
        continue
    if i == 3:
        break
    print(i)

print(3 * "===")

n = 10
while n > 3:
    n -= 4
print(n)
