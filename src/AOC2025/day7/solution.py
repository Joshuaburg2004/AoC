#!/usr/bin/python3.15
import os
import sys


def read_file(filename) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as f:
        return f.readlines()


def solve(filename) -> tuple[int, int]:
    inp = read_file(filename)
    first_row, *last_rows = inp
    start = first_row.index("S")
    num_splits = 0

    beams = [0] * len(first_row)
    beams[start] = 1

    for row in last_rows:
        for col, char in enumerate(row):
            if not (char == "^" and beams[col]):
                continue
            num_splits += 1
            beams[col - 1] += beams[col]
            beams[col + 1] += beams[col]
            beams[col] = 0
    return num_splits, sum(beams)


if __name__ == "__main__":
    print(solve("input.txt"))
