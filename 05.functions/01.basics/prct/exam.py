def mask_word(word: str, guessed: set) -> str:
    result = []
    for letter in word:
        if letter in guessed:
            result.append(letter)
        else:
            result.append("_")
    return " ".join(result)


res = mask_word("spirit", {"i", "p"})
print(f"{res}: res")
