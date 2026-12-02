#!/usr/bin/env python3
import os
import sys
from collections import Counter

# roygbv
RED_DISTS = {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6}
ORANGE_DISTS = {"o": 6, "y": 1, "g": 2, "b": 3, "v": 4, "r": 5}
YELLOW_DISTS = {"o": 5, "y": 6, "g": 1, "b": 2, "v": 3, "r": 4}
GREEN_DISTS = {"o": 4, "y": 5, "g": 6, "b": 1, "v": 2, "r": 3}
BLUE_DISTS = {"o": 3, "y": 4, "g": 5, "b": 6, "v": 1, "r": 2}
VIOLET_DISTS = {"o": 2, "y": 3, "g": 4, "b": 5, "v": 6, "r": 1}

DISTANCE_COLORS = {
    "r": RED_DISTS,
    "o": ORANGE_DISTS,
    "y": YELLOW_DISTS,
    "g": GREEN_DISTS,
    "b": BLUE_DISTS,
    "v": VIOLET_DISTS,
}


def read_file(filename: str) -> str:
    with open(os.path.join(sys.path[0], filename)) as f:
        return f.readline()
    return ""


def common(filename: str, for_max: bool = False) -> int:
    distance = 0
    pos = "r"
    content: str = read_file(filename)
    content_list: list[str] = list(content.strip())
    content_dict: dict[str, int] = Counter(content_list)
    for i in range(len(content_list)):
        dist_dict = DISTANCE_COLORS[pos]
        if not for_max:
            ch = content_list[i]
        else:
            dist_rev = {v: k for k, v in dist_dict.items()}
            ch = (
                pos if content_dict[pos] != 0 else dist_rev[max(dist_dict.values()) - 1]
            )
        if for_max:
            content_dict[pos] -= 1
        distance += dist_dict[ch]
        pos = ch
    return distance


def part1(filename: str) -> int:
    return common(filename, False)


def part2(filename: str) -> int:
    return common(filename, True)


def main():
    filename = "input.txt"
    print(part1(filename))
    print(part2(filename))


if __name__ == "__main__":
    main()
