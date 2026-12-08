def solveLine(str: line):
    return

def part_1(str: data):
    input="o??v???y\n??bg?v??\n??b?????"
    print(input)
    input=input.replace("?","\x00")
    print(input.encode("utf-8").hex())
    for line in input.splitlines():
        solveLine(line)


if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    # print(DATA)
    part_1(DATA)