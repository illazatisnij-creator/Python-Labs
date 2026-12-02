
segments = {
    "0": "abcdef",
    "1": "bc",
    "2": "abdeg",
    "3": "abcdg",
    "4": "bcfg",
    "5": "acdfg",
    "6": "acdefg",
    "7": "abc",
    "8": "abcdefg",
    "9": "abcdfg"
}

number = input()
border = "x" + "-" * (5 * len(number)) + "x"

print(border)

for row in range(7):
    line = ""
    for digit in number:
        s = segments[digit]

        if row in (0, 3, 6):
            segment = {0: "a", 3: "g", 6: "d"}[row]
            part = " -- " if segment in s else "    "
        else:
            left, right = ("f", "b") if row < 3 else ("e", "c")
            part = ("|" if left in s else " ") + "  " + ("|" if right in s else " ")

        line += part + " "

    print("|" + line + "|")

print(border)
