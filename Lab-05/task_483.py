n = int(input())
numbers = []
number = 1

while len(numbers) < n:
    numbers.extend([number] * number)
    number += 1

print(*numbers[:n])