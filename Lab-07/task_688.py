def make_permutations(numbers):
    if len(numbers) == 0:
        return [[]]

    result = []
    for i in range(len(numbers)):
        current = numbers[i]
        rest = numbers[:i] + numbers[i + 1:]
        for perm in make_permutations(rest):
            result.append([current] + perm)

    return result


numbers = list(map(int, input().split()))
print(make_permutations(numbers))
