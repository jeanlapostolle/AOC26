import operator
from collections import Counter
from helpers.input import openFile

f = openFile("day1.txt", True)
lines = f.readlines()
numbers = map(int, lines)
count = Counter(numbers)

most_common = count.most_common(3)
print(most_common[0][0]*most_common[1][0]*most_common[2][0])

least_common = sorted(count.items(), key=operator.itemgetter(1))[:3]
print(least_common[0][0]*least_common[1][0]*least_common[2][0])