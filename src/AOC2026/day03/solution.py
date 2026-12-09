#!/usr/bin/env python3
import os
import sys
from itertools import combinations

FILENAME = "input.txt"
TREE = "#"


def parse_input(data):
    return {
        (i, j) for i, row in enumerate(data) for j, pos in enumerate(row) if pos == TREE
    }


def solve(trees):
    part_one = part_two = 0
    for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
        if c2 <= c1:
            continue
        dr, dc = r2 - r1, c2 - c1
        vertex1 = (r1 + dc, c1 - dr)
        vertex2 = (r2 + dc, c2 - dr)
        if vertex1 in trees and vertex2 in trees:
            part_two += 1
            if dr == 0:
                part_one += 1
    return part_one, part_two


def main():
    with open(os.path.join(sys.path[0], FILENAME)) as input_file:
        data = input_file.read().splitlines()
    trees = parse_input(data)
    print(solve(trees))


if __name__ == "__main__":
    main()
