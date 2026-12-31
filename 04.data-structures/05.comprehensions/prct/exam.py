lines = [
    "Dune;18;120;5",
    "Dune;21;150;8",
    "Shrek;12;80;10",
    "error",
    "Shrek;15;90;0",
    "Alien;23;130;4",
]
print(f"{lines}: lines")

parts = [string.split(";") for string in lines]
print(f"{parts}: parts")

rows = [row for row in parts if len(row) == 4]
print(f"{rows}: rows")

sessions = [
    {"title": row[0], "hour": int(row[1]), "price": int(row[2]), "tickets": int(row[3])}
    for row in rows
]

[print(session) for session in sessions]

movies = sorted({item["title"] for item in sessions})
print(f"{movies}: movies")

revenues = [int(item["price"]) * int(item["tickets"]) for item in sessions]
print(f"{revenues}: revenues")

total = sum(revenues)
print(f"{total}: total")

has_empty = any(item["tickets"] == 0 for item in sessions)
print(f"{has_empty}: has_empty")

all_expensive = all(item["price"] >= 100 for item in sessions)
print(f"{all_expensive}: all_expensive")

evening = [
    f"{item['title']} {item['hour']}:00" for item in sessions if item["hour"] >= 18
]
print(f"{evening}: evening")

print(f"{revenues}: revenues")
new_prices = [
    item["price"] / 2 if item["hour"] < 18 else item["price"] for item in sessions
]
print(f"{new_prices}: new_prices")
