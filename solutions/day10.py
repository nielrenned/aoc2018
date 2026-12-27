import re

def process_raw_input(raw_input: str, is_test_input: bool):
    expr = re.compile(r'position=<\s*(-?\d+),\s+(-?\d+)> velocity=<\s*(-?\d+),\s+(-?\d+)>')
    points = []
    velocities = []
    for line in raw_input.strip().split('\n'):
        m = list(map(int, expr.match(line).groups()))
        points.append((m[0], m[1]))
        velocities.append((m[2], m[3]))
    return points, velocities


def solve(input):
    points, velocities = input
    prev_entropy = float('inf')
    seconds = 0
    while True:
        new_points = [(p[0] + v[0], p[1] + v[1]) for p, v in zip(points, velocities)]

        # Calculate total distance from center of mass as "entropy"
        mx = sum(x for x, _ in new_points) / len(new_points)
        my = sum(y for _, y in new_points) / len(new_points)
        entropy = sum(abs(p[0] - mx) + abs(p[1] - my) for p in new_points)
        if entropy > prev_entropy: break # Lowest "entropy" is the message spelled out

        prev_entropy = entropy
        points = new_points
        seconds += 1

    xs, ys = zip(*points)
    left, right, top, bottom = min(xs), max(xs), min(ys), max(ys)
    
    s = '\n'
    for y in range(top - 1, bottom + 2):
        for x in range(left - 1, right + 2):
            if (x, y) in points: s += '# '
            else: s += '  '
        s += '\n'
    yield s[:-1]

    yield seconds

