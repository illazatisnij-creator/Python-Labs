numbers = list(map(int, input().split()))
total = sum(numbers)

if total % 3 != 0:
    print("NO SOLUTIONS")
else:
    average = total // 3
    result = 0

    for number in numbers:
        if number > average:
            result += number - average

    print(result)