words = ["Python", "is", "fun", "today"]
print(f"{words}: words")

words_len = [len(word) for word in words]
print(f"{words_len}: words_len")

more_3_letters = [word.lower() for word in words if len(word) > 3]
print(f"{more_3_letters}: more_3_letters")

words_length = {name: len(name) for name in words}
print(f"{words_length}: words_length")
