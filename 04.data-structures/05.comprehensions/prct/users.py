users = [
    {"name": "Ann", "age": 30},
    {"name": "Bob", "age": 17},
    {"name": "Kate", "age": 22},
]
print(f"{users}: users")

mature = [item["name"] for item in users if item["age"] > 17]
print(f"{mature}: mature")

mature_dict = {item["name"]: item["age"] for item in users if item["age"] > 17}
print(f"{mature_dict}: mature_dict")
