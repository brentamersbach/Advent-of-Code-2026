from tabnanny import check
from typing import List
from bitstring import Bits

def checkCandidates(damaged_code: str, candidate_codes: List[str], damaged_indices: List[int]):
    for candidate_code in candidate_codes:
        check_code = ""
        for i in range(0, len(candidate_code)):
            if i in damaged_indices:
                check_code = check_code + "?"
            else:
                check_code = check_code + candidate_code[i]
        if check_code == damaged_code:
            print("Solution of %s is %s" % (damaged_code, candidate_code))
            return True
    return False

def buildCandidates(patterns: List[str], code_len: int):
    candidate_codes = []
    for pattern in patterns:
        repeats = int((code_len / len(pattern))) + 1
        candidate_code = pattern * repeats
        candidate_code = candidate_code[0:code_len]
        if candidate_code not in candidate_codes:
            candidate_codes.append(candidate_code)
    return candidate_codes

def solveCode(damaged_code: str):
    code_len = len(damaged_code)
    damaged_indices = []
    for i in range(0, code_len):
        if damaged_code[i] == "?":
            damaged_indices.append(i)
    if damaged_code[0] != "?":
        patterns = [damaged_code[0]]
    else:
        patterns = ["r","o","y","g","b","v"]
    candidates = buildCandidates(patterns, code_len)
    instructions = 0
    if checkCandidates(damaged_code, candidates, damaged_indices):
        instructions = 1

    if instructions == 0:
        for i in range(1, len(damaged_code) - 1):
            new_patterns = []
            new_char = damaged_code[0+i]

            if new_char == "?":
                for pattern in patterns:
                    for char in "roygbv":
                        new_pattern = pattern[0:i] + char
                        new_patterns.append(new_pattern)
            else:
                for pattern in patterns:
                    new_pattern = pattern + new_char
                    new_patterns.append(new_pattern)

            patterns = new_patterns
            candidate_codes = buildCandidates(patterns, code_len)

            result = checkCandidates(damaged_code, candidate_codes, damaged_indices)
            if result:
                # If we have a pattern match, the number of "instructions" should be the current length we are checking
                instructions = i + 1
                break

    if instructions > 0:
        print("Required instructions: %d" % instructions)
        return

    # If we get here, we were not able to find a solution for this line and need to bail
    raise RuntimeError(damaged_code)

def part_1(data: str):
    # input = data
    input = "rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????"

    for line in input.splitlines():
        try:
            solveCode(line)
        except RuntimeError as error:
            # Catch if the algorithm failed to find a solution
            print("Failed to find a solution for: %s" % error.args)

if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    part_1(DATA)