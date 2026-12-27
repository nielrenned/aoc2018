from collections import defaultdict
from dataclasses import dataclass

def process_raw_input(raw_input: str, is_test_input: bool):
    dependencies = defaultdict(set)
    steps = set()
    for line in raw_input.strip().split('\n'):
        parts = line.split(' ')
        required, step = parts[1], parts[7]
        steps.add(required); steps.add(step)
        dependencies[step].add(required)

    worker_count = 2 if is_test_input else 5
    step_duration = 0 if is_test_input else 60
    return steps, dependencies, worker_count, step_duration


def solve(input):
    yield _part1(input)
    yield _part2(input)


def _part1(input):
    steps, deps, _, _ = input
    completed = ''
    remaining = set(steps)
    while len(completed) < len(steps):
        available = sorted(step for step in remaining if all(dep in completed for dep in deps[step]))[0]
        completed += available
        remaining.remove(available)
    return completed


@dataclass
class Worker:
    step: str|None
    time: int

base_time = lambda c: ord(c) - ord('A') + 1

def _part2(input):
    steps, deps, worker_count, step_duration = input
    workers = [Worker(None, 0) for _ in range(worker_count)]
    remaining = set(steps)
    completed = ''
    seconds = 0
    
    while len(completed) < len(steps):
        available = sorted(step for step in remaining if all(dep in completed for dep in deps[step]))
        available_index = 0
        for worker in workers:
            # Assign the next available step, if possible
            if worker.step is None and available_index < len(available):
                worker.step = available[available_index]
                worker.time = base_time(worker.step) + step_duration
                remaining.remove(worker.step)
                available_index += 1

            # Do the work
            worker.time -= 1
            if worker.time == 0:
                completed += worker.step
                worker.step = None
        
        seconds += 1
    
    return seconds
        
