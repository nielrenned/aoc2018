from itertools import product

def process_raw_input(raw_input: str, _: bool):
    return int(raw_input.strip())


def power_level(serial, x, y):
    rackId = x + 10
    return ((((rackId * y) + serial) * rackId) // 100) % 10 - 5


def solve(input):
    grid = [[[0, power_level(input, x, y)] for x in range(300)] for y in range(300)]
    
    best_level = 0
    best_coords = None
    for n in range(2, 301):
        for x0, y0 in product(range(300 - n), repeat=2):
            level = (
                  grid[y0  ][x0][1]
                + grid[y0  ][x0+1][n-1]
                + grid[y0+1][x0  ][n-1]
                - grid[y0+1][x0+1][n-2]
                + grid[y0+n-1][x0+n-1][1]
            )
            grid[y0][x0].append(level)
            if level > best_level:
                best_level = level
                best_coords = (x0, y0, n)
        if n == 3:
            # Part 1
            yield f'{best_coords[0]},{best_coords[1]}'
    
    yield f'{best_coords[0]},{best_coords[1]},{best_coords[2]}'

