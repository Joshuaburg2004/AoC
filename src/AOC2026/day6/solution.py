#!/usr/bin/env python

import os
import sys
from collections import defaultdict

import numpy as np


def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as f:
        return [l.strip() for l in f.readlines()]
    return []


def build_graph(lines):
    graph = defaultdict(set)
    for line in lines:
        node, neighbors = line.split("-")
        node = int(node)
        for n in map(int, neighbors.split(",")):
            graph[node].add(n)
            graph[n].add(node)
    return graph


def get_middle_node(graph):
    unseen = set(graph.keys())
    while len(unseen) > 1:
        unseen -= {node for node in unseen if len(graph[node] & unseen) < 4}
    return unseen.pop()


def map_coordinates(graph):
    corner = next(n for n in graph if len(graph[n]) == 2)
    neighbor = next(iter(graph[corner]))

    seen = {corner, neighbor}
    row = [corner, neighbor]

    while len(graph[row[-1]]) > 2:
        next_node = min(graph[row[-1]] - seen, key=lambda n: len(graph[n]))
        seen.add(next_node)
        row.append(next_node)

    coords = {n: (i, 0) for i, n in enumerate(row)}

    for i in range(1, len(row)):
        next_row = []
        for node in row:
            min_degree = next(iter(graph[node] - seen))
            seen.add(min_degree)
            next_row.append(min_degree)

        coords |= {n: (j, i) for j, n in enumerate(next_row)}
        row = next_row

    return coords


if __name__ == "__main__":
    graph = build_graph([ln.strip() for ln in read_file("input.txt")])
    print(get_middle_node(graph))
    coords = map_coordinates(graph)

    target = np.array([[47, 29, 56], [30, 59, 35], [1, 1, 1]])

    actual = np.array(
        [
            [coords[n][0] for n in [1, 2, 3]],
            [coords[n][1] for n in [1, 2, 3]],
            [1, 1, 1],
        ]
    )

    M = np.round(target @ np.linalg.inv(actual)).astype(int)
    ans = M @ np.array([*coords[2026], 1])
    print(f"Point 2026 is at: {ans[0]}, {ans[1]}")
