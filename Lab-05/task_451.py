numbers = []
total = 0

while True:
    number = int(input())
    numbers.append(number)
    total += number
    if total == 0:
        break

result = 0
for number in numbers:
    result += number ** 2

print(result)