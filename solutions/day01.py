def process_raw_input(raw_input: str, _):
    return list(map(int, raw_input.strip().split('\n')))


def _part1(input):
    return sum(input)


def _part2(input):
    freqs = {0}
    freq = 0
    while True:
        for delta in input:
            freq += delta
            if freq in freqs:
                return freq
            freqs.add(freq)

def solve(input):
    yield _part1(input)
    yield _part2(input)