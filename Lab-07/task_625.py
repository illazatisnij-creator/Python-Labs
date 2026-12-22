def convert_text(text, n, m):
    count = 0
    for i in range(min(m, len(text))):
        if text[i].isupper():
            count += 1

    if count >= n:
        return text.upper()
    else:
        return text


text = input()
n, m = map(int, input().split())
print(convert_text(text, n, m))
