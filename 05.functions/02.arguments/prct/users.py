users = [
    {"name": "Ann", "city": "Chisinau", "age": 30},
    {"name": "Bob", "city": "Balti", "age": 30},
]


def find_users(users: list, **conditions):
    found = []
    for user in users:
        is_equal = all(user.get(key) == value for key, value in conditions.items())
        if is_equal:
            found.append(user)
    return found


print(find_users(users, city="Chisinau", age=30))
print(find_users(users, job="designer", age=30))
