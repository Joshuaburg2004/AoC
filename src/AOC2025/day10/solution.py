#!/usr/bin/env python3.15
import ast
import os
import re
import sys

from z3 import Int, Optimize, Or, Sum, sat


def parse_line(line: str) -> tuple[list[int], list[list[int]], list[int]] | None:
    pattern = re.compile(r"^\[(.*)\]\s(.*)\s{1}\{(.*)\}$")
    match_output = re.match(pattern, line)
    if match_output is None:
        return None
    lights = list(
        map(int, list(match_output.group(1).replace(".", "0").replace("#", "1")))
    )

    buttons = [
        [x] if isinstance((x := ast.literal_eval(buf)), int) else list(x)
        for buf in match_output.group(2).split(" ")
    ]
    joltage = list(map(int, list(match_output.group(3).split(","))))
    return lights, buttons, joltage


def read_file(
    filename: str,
) -> list[tuple[list[int], list[list[int]], list[int]]] | None:
    with open(os.path.join(sys.path[0], filename)) as outfile:
        to_return = []
        for line in outfile:
            parsed = parse_line(line)
            if parsed is None:
                return None
            to_return.append(parsed)
        return to_return


def solve_part1(lights: list[int], buttons: list[list[int]]) -> int | None:
    number_lights = len(lights)
    number_buttons = len(buttons)

    presses = [Int(f"p{i}") for i in range(number_buttons)]

    opt = Optimize()

    for p in presses:
        opt.add(Or(p == 0, p == 1))

    for light_idx in range(number_lights):
        total = 0
        for btn_idx, btn in enumerate(buttons):
            if light_idx in btn:
                total += presses[btn_idx]
        opt.add(total % 2 == lights[light_idx])
    opt.minimize(Sum(presses))
    if opt.check() == sat:
        m = opt.model()
        return sum(m[p].as_long() for p in presses)


def part_1(filename: str) -> int | None:
    score = 0
    lines = read_file(filename)
    if lines is None:
        return None
    for line in lines:
        lights, buttons, _ = line
        presses = solve_part1(lights, buttons)
        if presses is None:
            return None
        score += presses
    return score


def solve_part2(joltage: list[int], buttons: list[list[int]]) -> int | None:
    number_counters = len(joltage)
    number_buttons = len(buttons)
    presses = [Int(f"p{i}") for i in range(number_buttons)]
    opt = Optimize()
    for p in presses:
        opt.add(p >= 0)
    for counter_id in range(number_counters):
        total = sum(
            presses[button_id]
            for button_id, button in enumerate(buttons)
            if counter_id in button
        )
        opt.add(total == joltage[counter_id])
    opt.minimize(Sum(presses))

    if opt.check() == sat:
        m = opt.model()
        return sum(m[p].as_long() for p in presses)
    return None


def part_2(filename: str) -> int | None:
    score = 0
    lines = read_file(filename)
    if lines is None:
        return None
    for line in lines:
        _, buttons, joltage = line
        presses = solve_part2(joltage, buttons)
        if presses is None:
            return None
        score += presses
    return score


if __name__ == "__main__":
    print(part_2("input.txt"))
