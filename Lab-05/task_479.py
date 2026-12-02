import math

x = 0
y = 0

while True:
    command = input()
    if command == "":
        break

    direction, steps = command.split()
    steps = int(steps)

    if direction == "UP":
        y += steps
    elif direction == "DOWN":
        y -= steps
    elif direction == "LEFT":
        x -= steps
    elif direction == "RIGHT":
        x += steps

print(round(math.sqrt(x ** 2 + y ** 2)))