
n = int(input())
synonyms = {}

for i in range(n):
    first, second = input().split()
    synonyms[first] = second
    synonyms[second] = first

word = input()
print(synonyms[word])
