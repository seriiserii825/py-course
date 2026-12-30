people = [("Ann", "Кишинёв"), ("Bob", "Бельцы"), ("Kate", "Кишинёв")]
print(f"{people}: people")

people_dict = {}
print(f"{people_dict}: people_dict")

for i in people:
    name, city = i
    people_dict[name] = city

print(f"{people_dict}: people_dict")
