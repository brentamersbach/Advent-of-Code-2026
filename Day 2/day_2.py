def part1(data):
    waypoints = dict(r=0, o=1, y=2, g=3, b=4, v=5)
    pos = waypoints["r"]
    pathString = data
    total = 0
    for char in pathString:
        dest = waypoints[char]
        if dest > pos: # If just moving up the list, use simple calculation
            diff = dest - pos
        elif dest <= pos: # Handle wraparound
            diff = dest - pos + 6
        print("From %s to %s is distance %d" % (pos, waypoints[char], diff))
        total += diff
        print("Total: %d" % total)
        pos = waypoints[char]

if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    part1(DATA)