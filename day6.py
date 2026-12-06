import itertools
from cmath import sqrt
from collections import Counter
from math import isqrt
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
from matplotlib import pyplot as plt
from more_itertools import peekable, strip
from more_itertools.recipes import flatten, pairwise
from itertools import cycle
import copy
from functools import reduce, cache
from collections import deque

from networkx import display
from networkx.algorithms import isomorphism
from sympy import symbols, Function, Eq, Piecewise
from sympy import solve
from shapely.geometry.polygon import Polygon, LinearRing
from scipy import ndimage
from heapq import heappop, heappush
from dataclasses import dataclass, field

load_dotenv()

def light_lookup(input_lines: list[str]) -> dict:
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
    return current_lights


def part1_solve(input_lines: list[str]) -> int:
    current_lights = light_lookup(input_lines)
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

def part2_solve(input_lines: list[str]) -> tuple | None:
    current_lights = light_lookup(input_lines)
    g = nx.Graph()
    for k, v in current_lights.items():
        if not g.has_node(k):
            g.add_node(k)
        for connected_id in v:
            if not g.has_node(connected_id):
                g.add_node(connected_id)
            g.add_edge(k, connected_id)

    axis_length = isqrt(len(g.nodes))
    match_graphs = isomorphism.GraphMatcher(g, nx.grid_2d_graph(axis_length, axis_length))
    match_graphs.is_isomorphic() # build the mapping tables as a side effect of doing the check for isomorphism ( I know it is isomorphic by nature of the input )
    vectors = dict(zip(range(1, 4), (47 + 30j, 29 + 59j, 56 + 35j)))
    points = [complex(*match_graphs.mapping[node_id]) for node_id in [1, 2, 3, 2026]] # get the imaginary locations of the target_points

    # I don't know got to do the rotations of the grid and this formula works that reddit says
    transpose = vectors[1] - points[0]
    rotation1 = lambda z, c: (z + transpose - vectors[1]) * c + vectors[1]
    rotation2 = lambda z, c: (z + transpose - vectors[1]).conjugate() * c + vectors[1]

    # rotate 4 different ways max because 2d grid
    # z dimension multiplier for imaginary vector
    for location_fn, z in itertools.product((rotation1, rotation2), range(4)):
        matches = 0
        match_point = None
        for point in points:
            match_point = location_fn(point, 1j ** z)
            if match_point in vectors.values():
                matches += 1
        if matches == 3 and match_point is not None:
            return int(match_point.real), int(match_point.imag)  # convert to int position from vector
    return None


def main() -> None:
    puzzle = Puzzle(year=2026, day=6)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    # ic(part1_solve(example_data))
    ic(part1_solve(puzzle.input_data.splitlines()))

    # ic(part2_solve(example_data))
    ic(part2_solve(puzzle.input_data.splitlines()))



if __name__ == '__main__':
    main()
