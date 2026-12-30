book = {
    "ann": 443322,
    "bob": 4442233,
    "michael": 4555,
}

name = input("Name: ")
if not name in book:
    print(f"{name} not found")
else:
    print(f"phone: {book.get(name, 'Not found')}")
