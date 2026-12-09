from typing import List
from bitstring import Bits

def buildCandidates(target: str, length: int):
    candidate_list: [str] = []
    target_len = len(target)
    repeats = int(target_len / length) + 1
    chars = target[0:length]

    for char in chars:
        print(char)
    return candidate_list

def checkCandidates(target: str, candidates: List[str]):
    for candidate in candidates:
        target_bytes = target.encode("utf-8")
        candidate_bytes = candidate.encode("utf-8")
        print("Target: %s, Candidate: %s" % (target_bytes.hex(), candidate_bytes.hex()))
        result = Bits.from_bytes(target_bytes) & Bits.from_bytes(candidate_bytes)
        result = result.to_bytes()
        print("Result: %s" % result.hex())
        if result == target_bytes:
            print("Solution of %s is %s" % (target, candidate))
            return True
    return False

def solveLine(line: str):
    line = line.replace("?", "\x00")
    for i in range(1, len(line)):
        print(line)
        candidates = buildCandidates(line, i)
        result = checkCandidates(line, candidates)
        if result:
            print("Required instructions: %s" % i)
            return i
    raise RuntimeError(line)

def part_1(data: str):
    input="o??v???y\n??bg?v??\n??b?????"
    for line in input.splitlines():
        try:
            solveLine(line)
        except RuntimeError as error:
            print("Failed to find a solution for: %s" % error.args)

if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    # print(DATA)
    part_1(DATA)