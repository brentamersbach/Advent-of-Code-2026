def runRobot(data):
    pos = waypoints["r"]
    path_string = data
    total = 0
    for char in path_string:
        dest = waypoints[char]
        diff = 0
        if dest > pos:  # If just moving up the list, use simple calculation
            diff = dest - pos
        elif dest <= pos:  # Handle wraparound
            diff = dest - pos + 6
        total += diff
        pos = waypoints[char]
    return total

def part1(data):
    total = runRobot(data)
    print("Part 1 Total: %d" % total)

def part2(data):
    unsorted_path = data

    counts = dict()
    for char in "roygbv":
        counts[char] = unsorted_path.count(char)

    sorted_path = ""
    for char in "rvbgyo": # Walk backward through the list to get maximum distance each step
        sorted_path = sorted_path + (char * counts[char])

    total = runRobot(sorted_path)
    print("Part 2 Total: %d" % total)

if __name__ == '__main__':
    waypoints = dict(r=0, o=1, y=2, g=3, b=4, v=5)

    with open('input','r') as inputFile:
        DATA = inputFile.read()

    part1(DATA)
    part2(DATA)