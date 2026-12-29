import math

bottles_count = 12
total_bottles = 100
boxes = math.ceil(total_bottles / bottles_count)
rest = total_bottles % bottles_count
print(boxes)
print(rest)
