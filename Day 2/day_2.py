def part1(data):
    pos = waypoints["r"]
    path_string = data
    total = 0
    for char in path_string:
        dest = waypoints[char]
        diff = 0
        if dest > pos: # If just moving up the list, use simple calculation
            diff = dest - pos
        elif dest <= pos: # Handle wraparound
            diff = dest - pos + 6
        # print("From %s to %s is distance %d" % (pos, waypoints[char], diff))
        total += diff
        pos = waypoints[char]
    print("Total: %d" % total)

def part2(data):
    pos = waypoints["r"]
    unsorted_path = data
    total = 0

    counts = dict()
    for char in "roygbv":
        counts[char] = unsorted_path.count(char)

    sorted_path = ""
    for char in "rvbgyo":
        sorted_path = sorted_path + (char * counts[char])
    part1(sorted_path)

if __name__ == '__main__':
    waypoints = dict(r=0, o=1, y=2, g=3, b=4, v=5)
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    part1(DATA)
    part2(DATA)