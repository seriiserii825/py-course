sentence = input("Sentence: ").lower()
words = sentence.split()
print(f"{words}: words")
set_words = set(words)
print(f"{set_words}: set_words")

print(f"{len(set_words)}: len(set_words)")
