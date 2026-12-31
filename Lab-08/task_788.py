import random


def pick_random_word(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as file:
        words = [line.strip() for line in file if line.strip()]
    return random.choice(words)


filename = input()
print(pick_random_word(filename))
