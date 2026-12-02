import sys
import math

if __name__ == '__main__':
    valueDict = {}
    with open("input","r") as inputFile:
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
    print("Top 3: %s %s %s" %(top3[0:3]))
    result = math.prod(top3)
    print("Result: %d" % result)