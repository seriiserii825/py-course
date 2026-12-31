a = {1, 2, 3}
b = {3, 4}
print(len(a | b))  # 1,2,3,4
print(a & b)  # 3
print(a - b)  # 1, 2
print({1, 2} <= a)  # True
a.add(3)
print(len(a))  # 3
