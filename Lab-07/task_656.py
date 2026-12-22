def deposit_amount(n, p, m):
    total = n * (1 + p / 100) ** m
    return total


n = float(input())
p = float(input())
m = int(input())
print(f"{deposit_amount(n, p, m):.2f}")
