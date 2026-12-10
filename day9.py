import math
from collections import Counter
from operator import mul
from typing import Tuple
from urllib.response import addinfo

import more_itertools
import networkx
import networkx as nx
import shapely
from aocd.models import Puzzle
from icecream import ic
from dotenv import load_dotenv
import numpy as np
from more_itertools import peekable, strip
from more_itertools.recipes import flatten, pairwise, unique
from itertools import cycle, combinations
import copy
from functools import reduce, cache
from collections import deque

from shapely import LineString
from sympy import symbols, Function, Eq, Piecewise
from sympy import solve
from shapely.geometry.polygon import Polygon, LinearRing
from scipy import ndimage
from heapq import heappop, heappush
from dataclasses import dataclass, field
from itertools import pairwise

load_dotenv()




def position_value(input_char: str, row: int, col: int) -> int:
    print_times = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    return print_times.get(input_char, 0) * ( 1 + row + (col * 1000))

def print_time(output_grid: list[str]) -> int:
    total = 0
    for x, row in enumerate(output_grid):
        for y, char in enumerate(row):
            total += position_value(char, x, y)
    return total


def initialize_grid(input_lines: list[str]) -> dict:
    the_grid = {}
    for x, row in enumerate(input_lines):
        for y, char in enumerate(row):
            the_grid[(y, x)] = char
    return the_grid


@dataclass
class Neighbors:
    E: str | None
    W: str | None
    N: str | None
    S: str | None



def part1_solve(input_lines: list[str]) -> int:
    grid = initialize_grid(input_lines)

    completed_positions = set()
    for coord, value in grid.items():
        if value != '.':
            completed_positions.add(coord)

    while len(completed_positions) < len(grid.keys()):
        for coord, value in grid.items():
            if coord in completed_positions:
                continue
            x, y = coord
            neighbors = Neighbors(E=grid.get((x - 1, y)),
                                  W=grid.get((x + 1, y)),
                                  N=grid.get((x, y + 1)),
                                  S=grid.get((x, y - 1)))
            # if neighbors.N is None and neighbors.E is None:
            # if neighbors.N is None and neighbors.W is None:
            # if neighbors.S is None and neighbors.E is None:
            # if neighbors.S is None and neighbors.W is None:














    return 0


def part2_solve(input_lines: list[str], begin_range: int, end_range: int) -> int:
    return 0

def main() -> None:
    # ic(print_time(['F-7',
    #                '|#|',
    #                'L-J']))

    puzzle = Puzzle(year=2026, day=9)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    ic(part1_solve(example_data))
    # ic(part1_solve(puzzle.input_data.splitlines()))

    # ic(part2_solve(example_data, 20, 50))
    # # Guessed around and did preliminary runs until I found likely range and this works
    # # Then brute force calculate in the range of where the largest area is,
    # # only was able to do this by eliminating the top range by running it all night and getting no hits
    # ic(part2_solve(puzzle.input_data.splitlines(), 1_400_000_000, 1_500_000_000))



if __name__ == '__main__':
    main()
