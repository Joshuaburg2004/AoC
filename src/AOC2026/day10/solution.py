#!/usr/bin/env python

import os
import sys
from collections import deque
from heapq import heappop, heappush

DIRECTIONS: list[tuple[int, int]] = [
    (-1, 0),
    (-1, 1),
    (0, 1),
    (1, 1),
    (1, 0),
    (1, -1),
    (0, -1),
    (-1, -1),
][::2]
INF = float("inf")


def add(*ps):
    return tuple(map(sum, zip(*ps)))


def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as file:
        return file.read().splitlines()
    return []


def parse_content(content: list[str]) -> list[list[str]]:
    maze_lines = [[]]
    for line in content:
        if not line:
            maze_lines.append([])
        else:
            maze_lines[-1].append(line)
    return maze_lines


def parse_maze(
    lines: list[str],
) -> tuple[set[tuple[int, int]], set[tuple[int, int]], set[tuple[int, int]]]:
    starts, shelters, spaces = set(), set(), set()
    for i, l in enumerate(lines):
        for j, c in enumerate(l):
            p = i, j
            if c == "@":
                starts.add(p)
            if c == "S":
                shelters.add(p)
            if c in ".S@":
                spaces.add(p)
    return starts, shelters, spaces


def adj(p):
    return [add(p, d) for d in DIRECTIONS]


# Here for debugging.
def print_maze(mazes: list[list[str]]) -> None:
    for maze in mazes:
        for line in maze:
            print(line)
        print()


def solve_costs(starts, spaces):
    costs = dict.fromkeys(spaces, INF)
    for p in starts:
        costs[p] = 0
    q = deque(a for p in starts for a in adj(p))
    while q:
        p = q.popleft()
        if p not in costs:
            continue
        new_cost = min(costs.get(a, INF) for a in adj(p)) + 1
        if new_cost < costs[p]:
            costs[p] = new_cost
            q.extend(adj(p))
    return costs


def solve_maze(
    starts: set[tuple[int, int]],
    shelters: set[tuple[int, int]],
    spaces: set[tuple[int, int]],
) -> list[float]:
    costs = solve_costs(starts, spaces)
    m = map(costs.get, shelters)
    return [f for f in m if f is not None]


def part_1(filename: str = "input.txt"):
    content = read_file(filename)
    maze_lines = parse_content(content)
    total = 1
    for maze in maze_lines:
        num = sum(solve_maze(*parse_maze(maze)))
        total *= num
    return total


def step(state, direction, spaces):
    old = list(state)
    new = [add(p, direction) for p in old]
    return frozenset(n if n in spaces else o for n, o in zip(new, old))


def solve_broad(starts, shelters, spaces):
    heuristic = solve_costs(shelters, spaces)

    def h(s):
        return max(heuristic[p] for p in s)

    start_state = frozenset(starts)
    target = frozenset(shelters)
    g_score = {}
    g_score[start_state] = 0

    def f(s):
        return g_score[s] + h(s)

    f_score = {}
    f_score[start_state] = f(start_state)
    heap = [(f(start_state), start_state)]
    open_set = {start_state}
    while heap:
        _, current = heappop(heap)
        open_set.remove(current)
        if current == target:
            return g_score[current]
        for neighbour in (step(current, d, spaces) for d in DIRECTIONS):
            tentative_g = g_score[current] + 1
            if tentative_g < g_score.get(neighbour, INF):
                g_score[neighbour] = tentative_g
                fs = f_score[neighbour] = f(neighbour)
                if neighbour not in open_set:
                    open_set.add(neighbour)
                    heappush(heap, (fs, neighbour))
    raise RuntimeError("NO")


def part_2(filename: str = "input.txt"):
    content = read_file(filename)
    maze_lines = parse_content(content)
    total = 1
    for maze in maze_lines:
        num = solve_broad(*parse_maze(maze))
        total *= num
    return total


def main():
    print(part_1())
    print(part_2())


if __name__ == "__main__":
    main()
