import math
from collections import deque
from dataclasses import dataclass, field
from itertools import repeat

import networkx as nx
import numpy as np
from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()





def part1_solve(input_data:str) -> int:
    maze_counts = {}
    for region_data in input_data.split('\n\n'):
        mazes = []
        maze_lines = region_data.splitlines()
        grid = []
        for region_line in maze_lines[1:len(maze_lines) - 1]:
            grid_line = ''
            for index, element in enumerate(region_line):
                if index == 0 or index == len(region_line) - 1:
                    continue
                grid_line += element
            grid.append(grid_line)

        rotated = [''.join(elem) for elem in zip(*grid[::-1])]
        skip_line = ''.join((repeat('#', len(rotated[0]))))
        current_maze = [rotated[0]]
        for rotated_line in rotated[1:]:
            if rotated_line == skip_line:
                mazes.append(current_maze)
                current_maze = []
                continue
            current_maze.append(rotated_line)
        mazes.append(current_maze)


        for maze_index, maze in enumerate(mazes):
            maze_detail = np.rot90(np.array([list(elem) for elem in maze], str))
            # fixed_mazes.append(maze_detail)
            g = nx.Graph()
            for y, row in enumerate(maze_detail):
                row_length = len(row)
                for x, elem in enumerate(row):
                    if elem != '#':
                        east = None if x - 1 < 0 else maze_detail[y][x - 1]
                        if east is not None  and east != '#':
                            g.add_edge((y, x), (y, x - 1))
                        west = None if x + 1 > row_length - 1 else maze_detail[y][x + 1]
                        if west is not None and west != '#':
                            g.add_edge((y, x), (y, x + 1))
                        south = None if y + 1 > len(maze_detail) - 1 else maze_detail[y + 1][x]
                        if south is not None and south != '#':
                            g.add_edge((y, x), (y + 1, x))
                        north = None if y - 1 < 0 else maze_detail[y - 1][x]
                        if north is not None and north != '#':
                            g.add_edge((y, x), (y - 1, x))
            end_node = (len(maze_detail)-1, len(maze_detail[-1])-1)
            path = nx.shortest_path(g, (0,0), end_node)
            maze_counts[maze_index] = len(path) - 1
    return math.prod(maze_counts.values())


def part2_solve(input_lines: list[str]) -> int:
    return 0


def main() -> None:
    puzzle = Puzzle(year=2026, day=10)
    data = puzzle.input_data
    example = puzzle.examples.pop()

    ic(part1_solve(example.input_data))
    # ic(part1_solve(puzzle.input_data.splitlines()))
    #
    # ic(part2_solve(example_data))
    # ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()