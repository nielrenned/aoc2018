import re
from collections import defaultdict, Counter

START = 0
WAKE  = 1
SLEEP = 2

def process_raw_input(raw_input: str, _):
    expr = re.compile(r'.(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2}). (Guard #(\d+) begins shift|falls asleep|wakes up)')
    input = []
    for line in raw_input.strip().split('\n'):
        year, month, day, hour, minute, action_str, num = expr.match(line).groups()
        year, month, day, hour, minute = map(int, (year, month, day, hour, minute))
        if num is not None:
            input.append((year, month, day, hour, minute, START, int(num)))
        else:
            action = WAKE if action_str == 'wakes up' else SLEEP
            input.append((year, month, day, hour, minute, action, None))
    return input


def solve(input):
    sleep_totals = Counter()
    sleep_freqs = defaultdict(Counter)
    guard = None
    last_sleep = None
    for _, _, _, _, minute, action, num in sorted(input):
        if action == START: guard = num
        if action == SLEEP: last_sleep = minute
        if action == WAKE:
            sleep_totals[guard] += minute - last_sleep
            for m in range(last_sleep, minute):
                sleep_freqs[guard][m] += 1

    # Part 1
    guard, _ = sleep_totals.most_common(1)[0]
    minute, _ = sleep_freqs[guard].most_common(1)[0]
    yield guard * minute

    # Part 2
    best_guard = None
    best_minute = None
    best_freq = 0
    for guard, freqs in sleep_freqs.items():
        minute, freq = freqs.most_common(1)[0]
        if freq > best_freq:
            best_guard = guard
            best_minute = minute
            best_freq = freq
    yield best_guard * best_minute