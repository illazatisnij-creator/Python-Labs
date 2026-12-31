from collections import Counter
from pprint import pprint


def count_chars(filename: str) -> Counter:
    with open(filename, "r", encoding="utf-8") as file:
        return Counter(file.read().lower())


filename = input()
pprint(count_chars(filename))
