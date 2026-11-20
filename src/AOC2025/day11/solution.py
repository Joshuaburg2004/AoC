#!/usr/bin/env python3.15
from collections.abc import Iterable
from functools import cache
import os
import sys

def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as f:
        return f.readlines()
    return []


def create_graph(content: list[str]):
    graph: dict[str, list[str]] = {}

    for line in content:
        device, outputs = line.split(": ")
        graph[device] = outputs.split()
    return graph


def num_paths(graph: dict[str, list[str]], start: str, end: str, middle: Iterable[str] | None = None) -> int:
    middle_set = frozenset(middle if middle is not None else ())

    @cache
    def _num_paths(node: str, seen: frozenset[str]) -> int:
        if node == end:
            # Path is only valid if we've seen every "middle" device
            return 1 if seen == middle_set else 0

        new_seen = seen
        if node in middle_set:
            new_seen = seen | {node}
        return sum(
            _num_paths(next_node, new_seen)
            for next_node in graph.get(node, [])
        )

    return _num_paths(start, frozenset[str]())


def part_1(filename: str):
    graph = create_graph(read_file(filename))
    return num_paths(graph, "you", "out")


def part_2(filename: str):
    graph = create_graph(read_file(filename))
    return num_paths(graph, "svr", "out", middle=["dac", "fft"])


def main():
    filename = "input.txt"
    print(part_1(filename))
    print(part_2(filename))
    return 0


if __name__ == "__main__":
    main()
