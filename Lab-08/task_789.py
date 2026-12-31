def run_bank(filename: str) -> list[str]:
    accounts: dict[str, int] = {}
    output: list[str] = []

    with open(filename, "r", encoding="utf-8") as file:
        for raw_line in file:
            parts = raw_line.strip().split()
            if not parts:
                continue

            cmd = parts[0]

            if cmd == "DEPOSIT":
                name, summ = parts[1], int(parts[2])
                accounts[name] = accounts.get(name, 0) + summ
            elif cmd == "WITHDRAW":
                name, summ = parts[1], int(parts[2])
                accounts[name] = accounts.get(name, 0) - summ
            elif cmd == "BALANCE":
                name = parts[1]
                output.append("ERROR" if name not in accounts else str(accounts[name]))
            elif cmd == "TRANSFER":
                name1, name2, summ = parts[1], parts[2], int(parts[3])
                accounts[name1] = accounts.get(name1, 0) - summ
                accounts[name2] = accounts.get(name2, 0) + summ
            elif cmd == "INCOME":
                p = int(parts[1])
                for name, balance in accounts.items():
                    if balance > 0:
                        accounts[name] = balance + int(balance * p / 100)

    return output


filename = input()
for line in run_bank(filename):
    print(line)
