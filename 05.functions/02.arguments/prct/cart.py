def create_cart(owner, items=None):
    if items is None:
        items = []
    items.append(f"gift for {owner}")
    return items


print(create_cart("Ann"))
print(create_cart("Bob"))
