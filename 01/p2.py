from collections import Counter
import math

with open("input.txt", "r") as file:
    items = [int(line.strip()) for line in file]

haeufigkeit = Counter(items).most_common()[:-4:-1]

ergebnis = math.prod(wert for wert, anzahl in haeufigkeit)
print(ergebnis)
