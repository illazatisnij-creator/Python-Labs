import random


def random_number(n: int, m: int) -> None:
    if n > m:
        n, m = m, n
    print(random.randint(n, m))


n = int(input())
m = int(input())
random_number(n, m)
