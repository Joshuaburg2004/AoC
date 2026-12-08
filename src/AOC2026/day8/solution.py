#!/usr/bin/env python
import math
import os
import sys


def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as file_obj:
        return [l.strip() for l in file_obj]
    return []


def make_pass(s_input: str, step: int) -> str:
    step -= 1
    if len(s_input) <= 2 * step:
        # The step could not be executed.
        return ""
    if step != 0:
        return s_input + s_input[step: 2 * step + 1][::-1]
    return s_input + s_input[0]

def part_1(filename: str = "input.txt") -> str:
    content = read_file(filename)
    seed = content[0].split(": ")[1]
    start = int(content[1].split(": ")[1])
    length = int(content[2].split(": ")[1])
    curr_str = seed
    step = 1
    while len(curr_str) < start + length:
        curr_str = make_pass(curr_str, step)
        step += 1
    return curr_str[start - 1: start + length - 1]


def part_2(filename: str = "input.txt") -> str:
    content = read_file(filename)
    seed = content[0].split(": ")[1]
    start = int(content[1].split(": ")[1])
    length = int(content[2].split(": ")[1])
    start_adjust = 100000000000000
    curr_str = seed
    def recurse(index: int) -> str:
        if index < len(curr_str):
            return curr_str[index]
        curr = index - len(curr_str)
        tri = int(math.sqrt(8 * curr + 1) - 1) // 2
        row = (tri * (tri + 1)) // 2
        offset = curr - row
        rev_off = tri - offset
        next_val = tri + rev_off
        return recurse(next_val)
    return "".join(
            (recurse(i + start_adjust) for i in range(start - 1, length + start - 1))
        )


def main():
    print(part_1())
    print(part_2())


if __name__ == "__main__":
    main()
