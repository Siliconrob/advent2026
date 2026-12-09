import math
from collections import Counter
from copy import deepcopy
from operator import mul
from typing import Tuple
from urllib.response import addinfo

import more_itertools
import networkx
from aocd.models import Puzzle
from icecream import ic
from dotenv import load_dotenv
import numpy as np
from more_itertools import peekable, strip
from more_itertools.recipes import flatten, pairwise, unique
from itertools import cycle, combinations, islice
import copy
from functools import reduce, cache
from collections import deque
from sympy import symbols, Function, Eq, Piecewise
from sympy import solve
from shapely.geometry.polygon import Polygon, LinearRing
from scipy import ndimage
from heapq import heappop, heappush
from dataclasses import dataclass, field
from itertools import pairwise

load_dotenv()


@dataclass
class PasswordGenerator:
    seed: list[str]
    start_index: int
    length: int
    current_index: int



def part1_solve(input_lines: list[str]) -> str:
    generator = PasswordGenerator(seed=list(input_lines[0].split(":")[1].strip()),
                                  start_index=int(input_lines[1].split(":")[1].strip()),
                                  length=int(input_lines[2].split(":")[1].strip()),
                                  current_index=0)

    current_password = deepcopy(generator.seed)
    iteration_size = 1
    while len(current_password) < generator.length + generator.start_index:
        new_items = reversed(list(islice(current_password, generator.current_index, generator.current_index + iteration_size)))
        current_password += new_items
        generator.current_index += 1
        iteration_size += 1

    password = islice(current_password, generator.start_index - 1, generator.start_index + generator.length - 1)
    return ''.join(password)

# reddit tips to find index at arbitrary location
# password grows quadratically -> find square root to locate start index of root segment
# segment index is offset by current index
# recursively call the same function until you get back to seed index length and then pull corresponding element
def find_element(seed_elements: list[str], current_index: int) -> str:
    if current_index < len(seed_elements):
        return seed_elements[current_index]

    element_count = len(seed_elements)
    # Reddit suggestion is the index of the element is based on square roots so use quadratic formula to find element of loop
    # x = -b +- sqrt(b2 - 4ac) / 2a
    discriminant = math.sqrt(1 - (4 * (-2 * (current_index - element_count + 1))))
    n_index = math.ceil((-1 + discriminant) / 2)

    # index offset in the segment
    segment_index = current_index - ((n_index * (n_index + 1)) / 2)

    # recursion
    new_index = element_count + (((2 * n_index) - n_index - 2) - segment_index)
    return find_element(seed_elements, int(new_index))


def part2_solve(input_lines: list[str], final_index: int) -> str:
    generator = PasswordGenerator(seed=list(input_lines[0].split(":")[1].strip()),
                                  start_index=int(input_lines[1].split(":")[1].strip()),
                                  length=int(input_lines[2].split(":")[1].strip()),
                                  current_index=0)
    target_elements = []
    for z in range(generator.length):
        target_elements.append(find_element(generator.seed, generator.start_index + final_index + z -1))
    return ''.join(target_elements)

def main() -> None:
    puzzle = Puzzle(year=2026, day=8)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    # ic(part1_solve(example_data))
    # ic(part1_solve(puzzle.input_data.splitlines()))
    # ic(part1_solve(puzzle.input_data.splitlines(), 1000))

    ic(part2_solve(example_data, 100000000000000))
    ic(part2_solve(puzzle.input_data.splitlines(), 100000000000000))


if __name__ == '__main__':
    main()
