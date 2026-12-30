import random

deck = []

for i in range(4):
    deck.extend([2, 3, 4, 5, 6, 7, 8, 9, 10, 11])

print(f"{deck}: deck")
print(f"{len(deck)}: len(deck)")

player = []
computer = []
print(f"{player}: player")
print(f"{computer}: computer")

deck_len = len(deck)
for i in range(2):
    random_card = random.randint(0, len(deck))
    player.append(deck.pop(random_card))

for i in range(2):
    random_card = random.randint(0, len(deck))
    computer.append(deck.pop(random_card))

print(f"{player}: player, {sum(player)}")
print(f"{computer}: computer, {sum(computer)}")

while True:
    card = input("A card? y/n: ")
    if card == "y":
        random_card = random.randint(0, len(deck))
        player.append(deck.pop(random_card))
        print(f"{player}: player, {sum(player)}")
        if sum(player) > 21:
            print("Exited")
            break
        print(f"{deck}: deck")
    else:
        break

while sum(computer) < 17:
    random_card = random.randint(0, len(deck))
    computer.append(deck.pop(random_card))
    print(f"{computer}: computer")

print(f"computer: {sum(computer)}")
print(f"player: {sum(player)}")

if sum(computer) == sum(player):
    print("Deal")

if sum(computer) >= sum(player):
    print("Computer win")
else:
    print("You win")
