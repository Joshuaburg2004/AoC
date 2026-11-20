#!/usr/bin/env python3.15
import os
import re
import sys


def read_file(filename:str) -> str:
    with open(os.path.join(sys.path[0], filename)) as f:
        return f.read()
    return []


def part_1(content:str):
    SHAPE_WIDTH = SHAPE_HEIGHT = 3
    *raw_shapes, raw_regions = content.split("\n\n")

    shape_num_tiles: list[int] = []

    for raw_shape in raw_shapes:
        _, *grid = raw_shape.splitlines()
        assert len(grid) == SHAPE_HEIGHT
        assert all(len(row) == SHAPE_WIDTH for row in grid)
        shape_num_tiles.append(sum(ch == "#" for row in grid for ch in row))
    total = 0
    for raw_region in raw_regions.splitlines():
        width, height, *shape_quantities = (
            map(int, re.findall(r"\d+", raw_region))
        )

        max_presents_lower_bound = ((width // SHAPE_WIDTH) * (height // SHAPE_HEIGHT))
        num_presents = sum(shape_quantities)
        if num_presents <= max_presents_lower_bound:
            total += 1
            continue
        num_tiles_lower_bound = sum(
            tiles * quantity
            for tiles, quantity in zip(shape_num_tiles, shape_quantities)
        )
        region_num_tiles = width * height
        if num_tiles_lower_bound > region_num_tiles:
            continue

        assert False, "shape packing is complicated"
    return total


def main():
    filename = "input.txt"
    print(part_1(read_file(filename)))


if __name__ == "__main__":
    main()
