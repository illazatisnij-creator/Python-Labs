def my_power(a, n):
    if n == 0:
        return 1.0

    result = 1.0
    for i in range(abs(n)):
        result *= a

    if n < 0:
        return 1.0 / result
    return result


a = float(input())
n = int(input())
print(my_power(a, n))
