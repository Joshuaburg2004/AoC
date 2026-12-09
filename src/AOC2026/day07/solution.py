#!/usr/bin/env python

import os
import sys
from functools import partial

import z3


def read_file(filename: str = "input.txt") -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as f:
        return [l.strip() for l in f]
    return []


def do_between(locations: dict, start, end):
    start_coords = locations[start]()
    end_coords = locations[end]()
    return (
        (start_coords[0] + end_coords[0]) // 2,
        (start_coords[1] + end_coords[1]) // 2,
    )


def do_is_from(locations: dict, node, froms):
    start_coords = locations[node]()
    return (start_coords[0] + froms[0], start_coords[1] + froms[1])


def main():
    locations = dict()
    content = read_file()
    for line in content:
        parts = line.split(" ")
        node = parts[0]
        if "is at" in line:
            coords = tuple(map(int, parts[-1].split(",")))
            locations[node] = lambda coords=coords: coords
        elif "between" in line:
            b_start = parts[-3]
            b_end = parts[-1]
            assert parts[-2] == "and"
            locations[node] = partial(do_between, locations, b_start, b_end)
        elif "from" in line and "is" in line:
            assert parts[-2] == "from"
            start_node = parts[-1]
            froms = tuple(map(int, parts[-3].split(",")))
            locations[node] = partial(do_is_from, locations, start_node, froms)
        else:
            assert False
    print(locations["SHOVEL"]())
    return


def main_pt2():
    locations = dict()
    content = read_file()
    def get_or_create(n):
        if n not in locations:
            locations[n] = (z3.Real(f"{n}_x"), z3.Real(f"{n}_y"))
        return locations[n]

    solver = z3.Solver()
    for line in content:
        parts = line.split(" ")
        node = parts[0]
        if "is at" in line:
            coords = tuple(map(int, parts[-1].split(",")))
            d = get_or_create(node)
            solver.add(d[0] == coords[0])
            solver.add(d[1] == coords[1])
        elif "between" in line:
            b_start = parts[-3]
            b_end = parts[-1]
            assert parts[-2] == "and"
            target = get_or_create(node)
            source = get_or_create(b_start)
            end = get_or_create(b_end)
            solver.add(target[0] == ((source[0] + end[0]) / 2))
            solver.add(target[1] == ((source[1] + end[1]) / 2))
        elif "from" in line and "is" in line:
            assert parts[-2] == "from"
            start_node = parts[-1]
            froms = tuple(map(int, parts[-3].split(",")))

            target = get_or_create(node)
            source = get_or_create(start_node)
            solver.add(target[0] == (source[0] + froms[0]))
            solver.add(target[1] == (source[1] + froms[1]))
        else:
            assert False
    assert solver.check() == z3.sat
    model = solver.model()
    X_x, X_y = get_or_create("X")
    print(f"{model.evaluate(X_x)}, {model.evaluate(X_y)}")
    return



if __name__ == "__main__":
    main()
    main_pt2()
