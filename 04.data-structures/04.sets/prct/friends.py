ann_friends = ["Bob", "Kate", "Tom"]
print(f"{ann_friends}: ann_friends")
max_friends = ["Kate", "Tom", "Eva"]
print(f"{max_friends}: max_friends")

common_friends = set(ann_friends) | set(max_friends)
print(f"{common_friends}: common_friends")

ann_just_friends = set(ann_friends) - set(max_friends)
print(f"{ann_just_friends}: ann_just_friends")
