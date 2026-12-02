
numbers = list(map(int, input().split()))
seen = {}

for number in numbers:
    if number in seen:
        print("YES")
    else:
        print("NO")
        seen[number] = True
