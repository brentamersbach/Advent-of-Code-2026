from bitstring import Bits

def buildCandidates(target: str, length: int):
    candidate_list: [str] = []
    test_string = target[0:length]
    repeats = int(len(target) / len(test_string) + 1)
    test_string = test_string + (test_string * repeats)
    test_string = test_string[0:len(target)]
    candidate_list.append(test_string)
    print(test_string)

    return candidate_list


def checkCandidates(target: str, candidates: []):
    for candidate in candidates:
        target_bytes = target.encode("utf-8")
        candidate_bytes = candidate.encode("utf-8")
        print("Target: %s, Candidate: %s" % (target_bytes.hex(), candidate_bytes.hex()))
        result = Bits.from_bytes(target_bytes) & Bits.from_bytes(candidate_bytes)
        result = result.to_bytes()
        print("Result: %s" % result.hex())
        return result == target_bytes


def solveLine(line: str):
    line = line.replace("?", "\x00")
    print(line)
    line_bytes = line.encode("utf-8")

    for i in range(1, len(line) + 1):
        candidates = buildCandidates(line, i)
        checkCandidates(line, candidates)

    return

def part_1(data: str):
    input="o??v???y\n??bg?v??\n??b?????"
    print(input)
    for line in input.splitlines():
        solveLine(line)


if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    # print(DATA)
    part_1(DATA)