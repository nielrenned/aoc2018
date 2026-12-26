def process_raw_input(raw_input: str, _):
    return raw_input.strip()


def solve(input):
    yield _part1(input)
    yield _part2(input)


def reacts(c1, c2):
    return abs(ord(c1) - ord(c2)) == 32


def react(polymer):
    stack = []
    for c in polymer:
        if stack and reacts(stack[-1], c):
            stack.pop()
        else:
            stack.append(c)
    return len(stack)


def _part1(input):
    return react(input)


def _part2(input):
    return min(react(input.replace(c.upper(), '').replace(c, '')) 
               for c in 'abcdefghijklmnopqrstuvwxyz')
