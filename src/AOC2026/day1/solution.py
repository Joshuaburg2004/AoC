#!/usr/bin/env python3
import math
import os
import sys
from collections import Counter


def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as file:
        return file.readlines()
    return []


def str_list_inter(s: list[str]) -> list[int]:
    return [int(i) for i in s]


def common(filename: str, reverse: bool) -> int:
    content: list[str] = read_file(filename)
    aoc_input: list[int] = str_list_inter(content)
    aoc_dict: dict[int, int] = Counter(aoc_input)
    sorted_aoc_dict: dict[int, int] = {
        key: value
        for key, value in sorted(
            aoc_dict.items(), key=lambda item: item[1], reverse=reverse
        )
    }
    output = []
    for i, item in enumerate(sorted_aoc_dict.items()):
        output.append(item[0])
        if i >= 2:
            break
    return math.prod(output)


def part1(filename: str) -> int:
    return common(filename, reverse=True)


def part2(filename: str) -> int:
    return common(filename, reverse=False)


def main():
    filename = "input.txt"
    print(part1(filename))
    print(part2(filename))


if __name__ == "__main__":
    main()
