botPos = 0
patternPos = 1

done = False

reihenfolge = "rvbgyo"

with open("input.txt", "r") as file:
    items = list(file.read().replace("\n", ""))

pattern = "roygbv" * len(items)

sortiert = "".join(sorted(items, key=reihenfolge.index))

patternList = list(pattern)
sortiertList = list(sortiert)

while not done:
    if botPos >= len(items):
        done = True
        break

    if sortiertList[botPos] == patternList[patternPos]:
        botPos += 1
        patternPos += 1
    else:
        patternPos += 1

print(patternPos - 1)