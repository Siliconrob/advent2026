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
    regions = {}  # type: ignore[var-annotated]
    for region_index, region_data in enumerate(input_data.split('\n\n')):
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

        maze_counts = {}  # type: ignore[var-annotated]
        for maze_index, maze in enumerate(mazes):
            maze_detail = np.rot90(np.array([list(elem) for elem in maze], str))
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
            maze_counts.setdefault(maze_index, len(path) - 1)
        regions.setdefault(region_index, maze_counts)

    region_values = [sum(region.values()) for region in regions.values()]
    total = math.prod(region_values)
    return total


def manhattan_distance(point1: tuple[int, int], point2: tuple[int, int]) -> int:
    (x1, y1) = point1
    (x2, y2) = point2
    return abs(x1 - x2) + abs(y1 - y2)

@dataclass
class Maze:
    grid: nx.Graph
    robot_location: tuple[int, int] = (0,0)

@dataclass
class MazeRegion:
    mazes: list[Maze] = field(default_factory=list)


def parse_mazes(input_data: str) -> dict[int, MazeRegion]:
    parsed = {}
    for region_index, region_data in enumerate(input_data.split('\n\n')):
        regions = MazeRegion()
        mazes = []
        maze_lines = region_data.splitlines()
        if len(maze_lines) == 0:
            break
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
        simply_mazes = []
        for maze_index, maze in enumerate(mazes):
            maze_detail = np.rot90(np.array([list(elem) for elem in maze], str))
            end_node = (len(maze_detail) - 1, len(maze_detail[-1]) - 1)
            current_graph = nx.Graph()
            for y, row in enumerate(maze_detail):
                row_length = len(row)
                for x, elem in enumerate(row):
                    if elem != '#':
                        east = None if x - 1 < 0 else maze_detail[y][x - 1]
                        if east is not None  and east != '#':
                            start = (y,x)
                            end = (y, x - 1)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
                        west = None if x + 1 > row_length - 1 else maze_detail[y][x + 1]
                        if west is not None and west != '#':
                            start = (y,x)
                            end = (y, x + 1)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
                        south = None if y + 1 > len(maze_detail) - 1 else maze_detail[y + 1][x]
                        if south is not None and south != '#':
                            start = (y,x)
                            end = (y + 1, x)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
                        north = None if y - 1 < 0 else maze_detail[y - 1][x]
                        if north is not None and north != '#':
                            start = (y,x)
                            end = (y - 1, x)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
            simply_mazes.append(Maze(current_graph))
        parsed[region_index] = MazeRegion(simply_mazes)
    return parsed

#
# DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
#
# def can_move(region: np.array, pos: tuple[int, int], dir: tuple[int, int]) -> bool:  # type: ignore[valid-type]
#     i, j = pos
#     di, dj = dir
#     ni, nj = i + di, j + dj
#     if ni < 0 or ni >= len(region) or nj < 0 or nj >= region.shape[0]:
#         return False
#     return region[ni][nj] != '#'
#
# def move(region: np.array, pos: tuple[int, int], dir: tuple[int, int]) -> tuple[int, int]:
#     if not can_move(region, pos, dir):
#         return pos
#     i, j = pos
#     di, dj = dir
#     return (i + di, j + dj)

# @dataclass
# class Point:
#     location: tuple[int, int]
#
#     @property
#     def x(self) -> int:
#         return self.location[1]
#
#     @property
#     def y(self) -> int:
#         return self.location[0]
#
#     def distance(self, target: Point) -> int:
#         return abs(self.x - target.x) + abs(self.y - target.y)


def part2_solve(input_data:str) -> int:
    for region_id, region_mazes in parse_mazes(input_data).items():

        ic(region_mazes)

        # current_x = 0
        # current_y = 0
        # end_x, end_y = region_mazes[0].shape
        # end_x = end_x - 1
        # end_y = end_y - 1


        while current_x < end_x and current_y < end_y:
            for maze in region_mazes:
                start_point = np.array([current_x, current_y])
                end_point = np.array([end_x, end_y])
                man_dist = np.linalg.norm(start_point - end_point, ord=1)
            break
    return 0









def main() -> None:
    puzzle = Puzzle(year=2026, day=10)
    data = puzzle.input_data
    example = puzzle.examples.pop()

    # ic(part1_solve(example.input_data))
    # ic(part1_solve(puzzle.input_data))
    #

    example2 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

"""

    ic(part2_solve(example2))
    # ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()