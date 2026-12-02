import sys
import math

def part1():
    valueDict = {}
    with open("input", "r") as inputFile:
        lines = sorted(inputFile.readlines())
        for line in lines:
            key = line.strip()
            if key in valueDict:
                valueDict[key] += 1
            else:
                valueDict[key] = 0
    sortedDict = {}
    for key in sorted(valueDict, key=valueDict.get, reverse=True):
        sortedDict[key] = valueDict[key]
    top3 = (int(list(sortedDict)[0]), int(list(sortedDict)[1]), int(list(sortedDict)[2]))
    result = math.prod(top3)
    print("Part 1 Result: %d" % result)

if __name__ == '__main__':
    part1()