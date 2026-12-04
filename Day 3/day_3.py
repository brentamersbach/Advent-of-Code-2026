def part1(data):
    input_data = data
    grid: list[list[bool]] = []

    for line in input_data.splitlines():
        row = []
        for char in line:
            if char == '#':
                row.append(True)
            elif char == ".":
                row.append(False)
        grid.append(row)

    squares = 0
    for row in range(0,len(grid) - 1):
        for col in range(0,len(grid[row]) - 1):
            if grid[row][col]:
                max_width = len(grid[row]) - col
                max_height = len(grid) - row
                if max_width <= max_height:
                    max_span = max_width
                elif max_height < max_width:
                    max_span = max_height
                for span in range(1,max_span):
                    if grid[row + span][col + span]:
                        if grid[row + span][col] & grid[row][col + span]:
                            squares += 1
    print("Part 1 total squares: %s" % squares)
    return squares

def part2(data, part1_total):
    input_data = data

    grid: list[list[bool]] = []

    for line in input_data.splitlines():
        row = []
        for char in line:
            if char == '#':
                row.append(True)
            elif char == ".":
                row.append(False)
        grid.append(row)

    squares = 0

    for row in range(0,len(grid) - 1):
        for col in range(1,len(grid[row])):
            if grid[row][col]:
                ul = (row, col)

                for x_offset in range(1, ul[1] + 1):
                    for y_offset in range(1, len(grid) - ul[0]):
                        cand_x = ul[1] - x_offset
                        cand_y = ul[0] + y_offset
                        ll_cand = (cand_y, cand_x)
                        if grid[ll_cand[0]][ll_cand[1]]:
                            ll = ll_cand

                            side_len = ll[0] - ul[0]

                            ur = (ul[0] + x_offset, ul[1] + side_len)
                            lr = (ll[0] + x_offset, ll[1] + side_len)

                            try:
                                if grid[ur[0]][ur[1]] & grid [lr[0]][lr[1]]:
                                    squares += 1
                            except:
                                pass
    squares += part1_total
    print("Part 2 total squares: %d" % squares)

    return

if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()
    print(DATA)
    part1_total = part1(DATA)
    part2(DATA, part1_total)