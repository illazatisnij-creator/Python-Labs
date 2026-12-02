
rights = {}

n = int(input())

for i in range(n):
    name, *allowed = input().split()
    rights[name] = set(allowed)

operations = {"read": "R", "write": "W", "execute": "X"}

m = int(input())

for i in range(m):
    action, name = input().split()
    if operations[action] in rights[name]:
        print("OK")
    else:
        print("Access denied")
