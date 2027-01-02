import random


def mask_word(word: str, guessed: set) -> str:
    """show word with _ for not guessed"""
    result = []
    for letter in word:
        if letter in guessed:
            result.append(letter)
        else:
            result.append("_")
    return " ".join(result)


def is_won(word: str, guessed: set) -> bool:
    """check if all letters from word is in guessed"""
    return all(letter in guessed for letter in word)


def get_mistakes(word: str, guessed: set) -> list:
    """show wrong letters"""
    wrong_letters = []
    for letter in guessed:
        if letter not in word:
            wrong_letters.append(letter)
    return sorted(wrong_letters)


def is_lost(word: str, guessed: set, limit: int) -> bool:
    """check if wrong letters >= limit"""
    return len(get_mistakes(word, guessed)) >= limit


def check_letter(text: str, guessed: set) -> tuple:
    """check input is one letter and was guessed"""
    changed_text = text.strip().lower()
    if len(changed_text) != 1:
        return None, "Enter one letter"
    elif not "a" <= changed_text <= "z":
        return None, "Not a letter"
    elif changed_text in guessed:
        return None, "Already guessed"
    else:
        return changed_text, None


def choose_word(words: list) -> str:
    """chose word from list in random mode"""
    return random.choice(words)


def play(word: str, limit: int) -> bool:
    """start play and return True if won"""
    guessed = set()
    while True:
        masked_word = mask_word(word, guessed)
        print(f"{masked_word}: masked_word")

        mistakes = get_mistakes(word, guessed)
        print(f"{limit}: limit")
        print(f"{mistakes}: mistakes")

        while True:
            letter = input("Enter on letter: ")
            text, error = check_letter(letter, guessed)
            if error:
                print(f"{error}: error")
            if not error:
                guessed.add(text)
                break
        if is_won(word, guessed):
            break
        if is_lost(word, guessed, limit):
            break
    return is_won(word, guessed)


def main():
    words = [
        "apple",
        "bridge",
        "camera",
        "dragon",
        "engine",
        "forest",
        "guitar",
        "hammer",
        "island",
        "jungle",
        "kitchen",
        "lemon",
        "mirror",
        "needle",
        "orange",
        "pencil",
        "rocket",
        "silver",
        "tiger",
        "window",
    ]
    wins = 0
    games = 0

    while True:
        print(f"{'=' * 20}")
        word = choose_word(words)
        is_win = play(word, 8)
        if is_win:
            wins += 1
        games += 1
        print(f"Wins: {wins} of {games}")
        print(f"{word}: word")
        play_again = input("Play again, (y/n)")
        if play_again == "y":
            continue
        else:
            break


main()
