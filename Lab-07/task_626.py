def make_histogram(numbers):
    lines = []
    for num in numbers:
        lines.append("*" * num)
    return lines


raw = input().split(",")
numbers = []
for item in raw:
    item = item.strip()
    if item != "":
        numbers.append(int(item))

for line in make_histogram(numbers):
    print(line)
