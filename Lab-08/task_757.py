def read_last_lines(filename: str, n: int) -> list[str]:
    if n <= 0:
        return []
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    return [line.rstrip("\r\n") for line in lines[-n:]]


filename = input()
n = int(input())

for line in read_last_lines(filename, n):
    print(line)
