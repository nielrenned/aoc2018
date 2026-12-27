from functools import cache
from dataclasses import dataclass

@dataclass(frozen=True)
class Node:
    metadata: tuple[int]
    children: tuple[Node]


def process_raw_input(raw_input: str, _):
    input = tuple(map(int, raw_input.strip().split(' ')))
    root, _ = get_node(input)
    return root


def get_node(input, i=0):
    child_count = input[i]
    data_count  = input[i+1]

    j = i + 2
    children = []
    for _ in range(child_count):
        child, length = get_node(input, j)
        children.append(child)
        j += length

    metadata = input[j:j + data_count]
    return Node(metadata, tuple(children)), j + data_count - i


def solve(input):
    yield metadata_sum(input)
    yield node_value(input)


def metadata_sum(node):
    return sum(node.metadata) + sum(metadata_sum(c) for c in node.children)


@cache
def node_value(node):
    if len(node.children) == 0: return sum(node.metadata)
    return sum(node_value(node.children[i-1]) for i in node.metadata if 1 <= i <= len(node.children))