from itertools import combinations

def process_raw_input(raw_input: str, _):
    input = []
    for line in raw_input.strip().split('\n'):
        at_loc = line.index('@')
        id = int(line[1:at_loc-1])
        data = line[at_loc+2:]
        xy, lw = data.split(': ')
        x, y = map(int, xy.split(','))
        l, h = map(int, lw.split('x'))
        input.append((id, x, y, l, h))
    return input


def solve(input):
    overlap = set()
    all_ids = set(range(1, len(input) + 1))
    for (id1, x1, y1, l1, h1), (id2, x3, y3, l3, h3) in combinations(input, 2):
        x2, y2 = x1 + l1 - 1, y1 + h1 - 1
        x4, y4 = x3 + l3 - 1, y3 + h3 - 1

        # rects are [x1, x2] x [y1, y2] and [x3, x4] x [y3, y4]
        if (x1 > x4 or x3 > x2 or y1 > y4 or y3 > y2):
            # no overlap
            continue
        
        x_range = range(max(x1, x3), min(x2, x4) + 1)
        y_range = range(max(y1, y3), min(y2, y4) + 1)
        overlap.update((x, y) for x in x_range for y in y_range)
        all_ids.discard(id1); all_ids.discard(id2)
    yield len(overlap)
    yield all_ids.pop()
