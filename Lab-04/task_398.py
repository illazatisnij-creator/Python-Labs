text = input().upper()
roman = {"I": 1, "V": 5, "X": 10, "L": 50,
         "C": 100, "D": 500, "M": 1000}
result = 0

for i in range(len(text)):
    if i + 1 < len(text) and roman[text[i]] < roman[text[i + 1]]:
        result -= roman[text[i]]
    else:
        result += roman[text[i]]

print(result)