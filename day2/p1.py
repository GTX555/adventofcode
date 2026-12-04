botPos = 0
patternPos = 1

done = False

with open("input.txt", "r") as file:
    items = list(file.read().replace("\n", ""))

pattern = "roygbv" * len(items)
patternList = list(pattern)

while not done:
    if botPos >= len(items):
        done = True
        break

    if items[botPos] == patternList[patternPos]:
        botPos += 1
        patternPos += 1
    else:
        patternPos += 1

print(patternPos - 1)