#!/usr/bin/env python

import os
import sys

def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as file:
        return file.readlines()
    return []


def parse_content(content: list[str]) -> list[list[str]]:
    to_return = []
    inner = []
    for s in content:
        line = s.strip()
        if line == "":
            if inner == []:
                continue
            to_return.append(inner)
            inner = []
            continue
        inner.append(line)
    to_return.append(inner)
    return to_return


# Here for debugging.
def print_maze(mazes: list[list[str]]) -> None:
    for maze in mazes:
        for line in maze:
            print(line)
        print("")


# def solve_maze(maze: list[str]) -> int:


def common(filename: str):
    content = read_file(filename)
    mazes = parse_content(content)


def part_1(filename: str = "input.txt"):
    common(filename)



def main():
    part_1()


if __name__ == "__main__":
    main()
