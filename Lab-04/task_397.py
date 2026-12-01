shift = int(input())
text = input().lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"
result = ""

for char in text:
    if char == " ":
        result += alphabet[(shift - 1) % 26]
    elif char in alphabet:
        index = alphabet.index(char)
        result += alphabet[(index + shift) % 26]
    else:
        result += char

print(result)