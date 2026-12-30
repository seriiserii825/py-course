import random

number = random.randint(1, 100)

max_attempts = 7


for i in range(1, max_attempts + 1):
    print(f"Guess count: {i}")
    guess = int(input("Guess number: "))
    if number == guess:
        print(f"You win, number: {number}")
        break
    elif guess > number:
        print("Less")
    else:
        print("More")

else:
    print("You lose")
