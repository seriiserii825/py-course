students = [
    {"name": "Ann", "grades": [9, 10, 8]},
    {"name": "Bob", "grades": [6, 7, 5]},
    {"name": "Kate", "grades": [10, 10, 9]},
]
print(f"{students}: students")

max_student = {}
max_value = 0

for index, value in enumerate(students):
    grades = value["grades"]
    avg = sum(grades) / len(grades)
    print(f"{value['name']}, avg: {avg:.2f}")

    if avg > max_value:
        max_value = avg
        max_student["name"] = value["name"]
        max_student["avg"] = round(avg, 2)

print(f"{max_student}: max_student")
