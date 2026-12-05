#!/usr/bin/env python
import os
import sys

def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as file:
        line = file.readline().strip()
        return parse_data(line)
    return []


def parse_data(data):
    return [b[1:-1] for b in data.split()]

def run_instruction(raw_instruction, val):
    if 'bksp' in raw_instruction:
        return val // 10
    elif 'oct' in raw_instruction:
        return int(oct(val)[2:])
    elif '->' in raw_instruction:
        return int(str(val).replace(*raw_instruction.split('->')))
    elif '/' in raw_instruction:
        return val // int(raw_instruction[1:])
    elif '*' in raw_instruction:
        return val * int(raw_instruction[1:])
    else:
        return 10 * val + int(raw_instruction)

def dfs_with_max_depth(instructions, max_depth):
    visited = set()
    start = (int(0), int(0))
    visited.add(start)
    stack = [start]
    while stack:
        val, clicks = stack.pop()
        if clicks >= max_depth:
            continue
        for instruction in instructions:
            new_val = run_instruction(instruction, val)
            new_clicks = clicks + 1
            res = (new_val, new_clicks)
            if res not in visited:
                visited.add(res)
                stack.append(res)
    return sum(set([v for v, _ in visited]))

def dfs_with_max_screen(instructions, max_screen):
    visited = set()
    start = 0
    visited.add(start)
    stack = [start]
    while stack:
        val = stack.pop()
        for instruction in instructions:
            new_val = run_instruction(instruction, val)
            if len(str(new_val)) > max_screen:
                continue
            if new_val not in visited:
                visited.add(new_val)
                stack.append(new_val)
    return sum(visited)

def main():
    filename = "input.txt"
    print(dfs_with_max_depth(read_file(filename), 3))
    print(dfs_with_max_screen(read_file(filename), 4))


if __name__ == "__main__":
    main()