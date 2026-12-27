# A wild doubly-linked list appears! :O
class Node:
    value: int
    prev: Node
    next: Node

    def __init__(self, value, before, after):
        self.value = value
        self.prev = before
        self.next = after


def process_raw_input(raw_input: str, _):
    input = raw_input.strip().split(' ')
    player_count = int(input[0])
    last_marble = int(input[6])
    return player_count, last_marble


def solve(input):
    yield _part1(input)
    yield _part2(input)


def max_score(player_count, last_marble):
    first = Node(0, None, None)
    second = Node(1, first, first)
    first.next = first.prev = second

    current = second
    scores = {i: 0 for i in range(player_count)}

    for new_marble in range(2, last_marble + 1):
        if new_marble % 23 == 0:
            for _ in range(7): current = current.prev
            scores[new_marble % player_count] += new_marble + current.value
            # delete the node
            before, after = current.prev, current.next
            before.next = after
            after.prev = before
            current = after
        else:
            # insert the node
            before, after = current.next, current.next.next
            new_node = Node(new_marble, before, after)
            before.next = after.prev = new_node
            current = new_node

    return max(scores.values())


def _part1(input):
    return max_score(*input)
    

def _part2(input):
    player_count, last_marble = input
    return max_score(player_count, last_marble * 100)
