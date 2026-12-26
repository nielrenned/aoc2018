from itertools import product
from collections import defaultdict

INFINITY = float('inf')

def process_raw_input(raw_input: str, is_test_input: bool):
    points = []
    for line in raw_input.strip().split('\n'):
        points.append(tuple(map(int, line.split(', '))))
    return points, 32 if is_test_input else 10_000


def solve(input):
    yield _part1(input)
    yield _part2(input)


def get_nearest(points, x, y):
    dist = INFINITY
    nearest = None
    for px, py in points:
        d = abs(px - x) + abs(py - y)
        if d == dist:
            nearest = None
        if d < dist:
            nearest = (px, py)
            dist = d
    return nearest


def _part1(input):
    points, _ = input
    xs, ys = zip(*points)
    left, right, top, bottom = min(xs), max(xs), min(ys), max(ys)

    counts = defaultdict(int)
    for x, y in product(range(left, right + 1), range(top, bottom + 1)):
        if (nearest := get_nearest(points, x, y)) is not None:
            if x == left or x == right or y == top or y == bottom:
                counts[nearest] = INFINITY
            counts[nearest] += 1

    return max(value for value in counts.values() if value != INFINITY)


def total_dist_within(x, y, points, dist):
    total = 0
    for px, py in points:
        total += abs(px - x) + abs(py - y)
        if total >= dist: return False
    return True


def _part2(input):
    points, dist = input
    xs, ys = zip(*points)

    # Reduce the search space to the absolute worst cases
    min_x = min(x - dist // len(points) for x in xs)
    max_x = max(x + dist // len(points) for x in xs)
    min_y = min(y - dist // len(points) for y in ys)
    max_y = max(y + dist // len(points) for y in ys)

    return sum(total_dist_within(x, y, points, dist)
               for x, y in product(range(min_x, max_x + 1), range(min_y, max_y + 1)))