from collections import deque


def process_raw_input(raw_input: str, _):
    input = raw_input.strip().split(' ')
    player_count = int(input[0])
    last_marble = int(input[6])
    return player_count, last_marble


def solve(input):
    yield _part1(input)
    yield _part2(input)


def max_score(player_count, last_marble):
    circle = deque([0, 1]) # Python implements deques using linked lists
    scores = {i: 0 for i in range(player_count)}

    for new_marble in range(2, last_marble + 1):
        if new_marble % 23 == 0:
            circle.rotate(-7)
            scores[new_marble % player_count] += new_marble + circle.pop()
        else:
            circle.rotate(2)
            circle.append(new_marble)

    return max(scores.values())


def _part1(input):
    return max_score(*input)
    

def _part2(input):
    player_count, last_marble = input
    return max_score(player_count, last_marble * 100)
