def solve_farm(n, m):
    if m % 2 != 0:
        return None

    rabbits = (m - 2 * n) // 2
    chickens = n - rabbits

    if rabbits < 0 or chickens < 0:
        return None

    return chickens, rabbits


n, m = map(int, input().split())
answer = solve_farm(n, m)

if answer is None:
    print("NO SOLUTIONS!")
else:
    chickens, rabbits = answer
    print(chickens, rabbits)
