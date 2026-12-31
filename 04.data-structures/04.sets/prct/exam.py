students = {"Ann", "Bob", "Kate", "Tom", "Eva"}
print(f"{students}: students")

chess = ["Ann", "Bob", "Kate", "Bob"]
print(f"{chess}: chess")
music = ["Kate", "Tom", "Ann"]
print(f"{music}: music")

unique_chess = set()
print(f"{unique_chess}: unique_chess")
double_chess = set()
print(f"{double_chess}: double_chess")

for name in chess:
    if name in unique_chess:
        double_chess.add(name)
    else:
        unique_chess.add(name)

print(f"{unique_chess}: unique_chess")
print(f"{double_chess}: double_chess")

chess_set = set(chess)
print(f"{chess_set}: chess_set")
music_set = set(music)
print(f"{music_set}: music_set")

print(chess_set & music_set)
print(chess_set | music_set)

print(chess_set - music_set)
print(chess_set ^ music_set)

print(set(students) - (chess_set | music_set))


required = {"passport", "ticket", "jacket"}
print(f"{required}: required")
bags = {
    "Ann": {"passport", "ticket", "jacket", "camera"},
    "Bob": {"passport", "jacket"},
    "Kate": {"ticket", "camera"},
}
bags["Bob"].add("ticket")
print(f"{bags}: bags")

students_bags_items = set()

for name, values in bags.items():
    missing = []
    for item in required:
        students_bags_items = students_bags_items | values
        if item not in values:
            missing.append(item)
    if len(missing):
        print(f"{name}: missing {missing}")
    else:
        print(f"{name}: ready")

print(f"{students_bags_items}: students_bags_items")
