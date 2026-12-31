def word_frequency(filename: str) -> dict[str, int]:
    freq: dict[str, int] = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            for word in line.split():
                freq[word] = freq.get(word, 0) + 1
    return freq


filename = input()
print(word_frequency(filename))
