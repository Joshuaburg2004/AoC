#!/usr/bin/env python3.15

import os
import sys
from collections.abc import Iterable
from itertools import combinations
from math import dist, prod


class UnionFind[T]:
    def __init__(self, items: Iterable[T]):
        items_list = list(items)
        self.parent = {item: item for item in items_list}
        self.size = {item: 1 for item in items_list}

    def find(self, item: T) -> T:
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, item1: T, item2: T):
        root1, root2 = self.find(item1), self.find(item2)
        if root1 == root2:
            return
        if self.size[root1] < self.size[root2]:
            root1, root2 = root2, root1
        self.parent[root2] = root1
        self.size[root1] += self.size[root2]
        del self.size[root2]

    @property
    def set_sizes(self) -> list[int]:
        return list(self.size.values())


type Box = tuple[int, ...]


def read_file(filename: str) -> list[str]:
    with open(os.path.join(sys.path[0], filename)) as f:
        return f.readlines()


class Solution:
    def solve(self, inp: list[str]) -> tuple[int, int]:
        boxes: list[Box] = [tuple(map(int, line.split(","))) for line in inp]
        pairs = sorted(combinations(boxes, 2), key=lambda pair: dist(*pair))
        part_1, part_2 = None, None
        uf = UnionFind(boxes)
        num_initial_pairs = 1000
        for i, (box1, box2) in enumerate(pairs, start=1):
            uf.union(box1, box2)
            if i == num_initial_pairs:
                part_1 = prod(sorted(uf.set_sizes, reverse=True)[:3])
            if len(uf.set_sizes) == 1:
                part_2 = box1[0] * box2[0]
            if part_1 is not None and part_2 is not None:
                break
        else:
            assert False
        return part_1, part_2


if __name__ == "__main__":
    content = read_file("input.txt")
    sol = Solution()
    print(sol.solve(content))
