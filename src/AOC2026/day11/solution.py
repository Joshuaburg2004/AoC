#!/usr/bin/env python
import os
import sys


def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as file:
        return [l.strip() for l in file]
    return []


def do_calc(acc: int, calc: str):
    if '+' in calc:
        n = int(calc.split("+ ")[1])
        return acc + n
    else:
        n = int(calc.split(' -')[0])
        return n - acc


def parse_line(acc: int, line: str) -> int:
    # remove 'acc = ' from the string
    line = line[6:]
    split_line = line.split(" if ")
    calc = split_line[0]
    cond = ""
    if len(split_line) == 2:
        cond = split_line[1]
    if '<' in cond:
        n = int(cond.split("< ")[1])
        if acc > n:
            return acc
    elif '>' in cond:
        n = int(cond.split("> ")[1])
        if acc < n:
            return acc
    return do_calc(acc, calc)


def part_1(filename: str = "input.txt") -> int:
    content = read_file(filename)
    i = 2026
    for line in content:
        i = parse_line(i, line)
    return i


# P2
type TRange = tuple[int, int]
INF = 2 << 64

def cond_ranges(cond: str) -> tuple[TRange, TRange]:
    # Returns the range that match the condition, 
    #  and the range that does not match the condition
    match cond.split():
        case ["acc", "<", a]:
            return (-INF, int(a) - 1), (int(a), INF)
        case ["acc", ">", a]:
            return (int(a) + 1, INF), (-INF, int(a))
        case _:
            raise ValueError("Empty condition")

def intersect(ranges: list[TRange], cond_range: TRange) -> list[TRange]:
    out = []
    lo, hi = cond_range
    for mn, mx in ranges:
        if mn > hi or mx < lo:
            continue
        mn, mx = max(mn, lo), min(mx, hi)
        out.append((mn, mx))
    return out

def merge(ranges: list[TRange]) -> list[TRange]:
    # combines any overlapping ranges
    # [(1, 4), (2, 3), (3, 5), (8, 10)] => [(1, 5), (8, 10)]
    out = []
    ranges.sort()
    last_range = ranges[0]
    out = [last_range]
    for mn, mx in sorted(ranges):
        if mn <= last_range[1] + 1:
            last_range = (last_range[0], max(last_range[1], mx))
            out[-1] = last_range
        else:
            last_range = (mn, mx)
            out.append(last_range)
    return out

def rev(outp_ranges: list[TRange], expr: str, cond: str) -> list[TRange]:
    inp_ranges = []
    for (mn, mx) in outp_ranges:
        match expr.split():
            case ["acc", "=", "acc", "+", x]:
                inp_ranges.append((mn - int(x), mx - int(x)))
            case ["acc", "=", x, "-", "acc"]:
                inp_ranges.append((int(x) - mx, int(x) - mn))  # flips direction
            case _:
                raise ValueError(f"Could not parse {expr=}")
    if cond:
        pos, neg = cond_ranges(cond)
        inp_ranges = intersect(inp_ranges, pos)
        # Leave any parts of the output that would have skipped the instruction due to the condition alone
        inp_ranges += intersect(outp_ranges, neg)
    return merge(inp_ranges)

def part_2(filename: str = "input.txt"):
    instrs = read_file(filename)
    inp_ranges = [(2026, 2026)]
    for instr in reversed(instrs):
        expr, cond = instr, ""
        if "if" in instr:
            expr, cond = instr.split("if", maxsplit=1)
        inp_ranges = rev(inp_ranges, expr, cond)

    ans2 = sum((r[1] - r[0] + 1) for r in inp_ranges)
    return ans2


def main():
    print(part_1())
    print(part_2())


if __name__ == "__main__":
    main()