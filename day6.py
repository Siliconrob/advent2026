from collections import Counter
from operator import mul
from typing import Tuple
from urllib.response import addinfo

import more_itertools
import networkx
import networkx as nx
from aocd.models import Puzzle
from icecream import ic
from dotenv import load_dotenv
import numpy as np
from more_itertools import peekable, strip
from more_itertools.recipes import flatten, pairwise
from itertools import cycle
import copy
from functools import reduce, cache
from collections import deque
from sympy import symbols, Function, Eq, Piecewise
from sympy import solve
from shapely.geometry.polygon import Polygon, LinearRing
from scipy import ndimage
from heapq import heappop, heappush
from dataclasses import dataclass, field

load_dotenv()


# @dataclass
# class Light:
#     id: int
#     connections: list[int]
#
#
#     def add_text(self, new_text: str) -> None:
#         self.numbers_text.append(new_text)
#
#     def add(self, new_number: int) -> None:
#         self.numbers.append(new_number)


def part1_solve(input_lines: list[str]) -> int:
    current_lights = {}
    for input_line in input_lines:
        segments = input_line.split('-')
        new_id = int(segments[0])
        connected_ids = [int(z) for z in segments[1].split(',')]
        if new_id not in current_lights:
            current_lights[new_id] = connected_ids
        for connected_id in connected_ids:
            if connected_id not in current_lights:
                current_lights[connected_id] = [new_id]
            else:
                current_lights[connected_id].append(new_id)

    g = nx.Graph()
    for k, v in current_lights.items():
        if not g.has_node(k):
            g.add_node(k)
        for connected_id in v:
            if not g.has_node(connected_id):
                g.add_node(connected_id)
            g.add_edge(k, connected_id)
    k = nx.center(g)
    if len(k) == 1:
        return k[0]
    return k[0]


    # n_connected = 0
    # for k, v in current_lights.items():
    #     if len(v) > n_connected:
    #         n_connected = len(v)
    #
    # most_connected = [k for k,v in current_lights.items() if len(v) == n_connected]
    # if len(most_connected) == 1:
    #     return most_connected[0]
    # return most_connected[0]


def part2_solve(input_lines: list[str]) -> int:
    return 0



def main() -> None:
    puzzle = Puzzle(year=2026, day=6)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    # ic(part1_solve(example_data))
    # ic(part1_solve(puzzle.input_data.splitlines()))

    ic(part2_solve(example_data))
    # ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
