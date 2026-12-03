def part1(data):
    input_data = data
    grid: list[list[bool]] = []

    print(input_data)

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
                            print("%d,%d span %d is a square" % (row, col, span))
                            squares += 1
    print("Total squares: %s" % squares)

if __name__ == '__main__':
    with open('input','r') as inputFile:
        DATA = inputFile.read()

    part1(DATA)