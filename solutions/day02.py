from collections import Counter
from itertools import combinations

def process_raw_input(raw_input: str, _):
    return raw_input.strip().split('\n')


def _part1(input):
    contains_two   = 0
    contains_three = 0
    for s in input:
        counts = Counter(s).values()
        if 2 in counts: contains_two   += 1
        if 3 in counts: contains_three += 1
    return contains_two * contains_three


def _part2(input):
    for id1, id2 in combinations(input, 2):
        diff = None
        for j in range(len(id1)):
            if id1[j] != id2[j]:
                if diff is None: diff = j
                else: break
        else:
            break
    return id1[:diff] + id1[diff+1:]

def solve(input):
    yield _part1(input)
    yield _part2(input)