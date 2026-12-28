def process_raw_input(raw_input: str, _):
    lines = raw_input.strip().split('\n')
    initial_state = lines[0][len('initial state: '):]
    rules = {}
    for line in lines[2:]:
        rule_str, result = line.split(' => ')
        rule = tuple(c == '#' for c in rule_str)
        rules[rule] = result
    return initial_state, rules


def solve(input):
    initial_state, rules = input
    state = {i for i, c in enumerate(initial_state) if c == '#'}

    # Assume the pattern stabilizes before 300 runs
    # Note: Test input stabilizes to a triplet of increasing deltas >_<
    delta = 0
    for g in range(300):
        new_state = set()
        for i in range(min(state) - 2, max(state) + 3):
            rule = tuple(j in state for j in range(i - 2, i + 3))
            if rule in rules and rules[rule] == '#':
                new_state.add(i)
        delta = sum(new_state) - sum(state)
        state = new_state
        if g == 20: yield sum(state)

    yield sum(state) + delta * (50_000_000_000 - g)

