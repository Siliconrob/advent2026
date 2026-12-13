import enum
import heapq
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

INFINITY = 1_000_000_000

class Step(str, enum.Enum):
    UP = "U"
    DOWN = "D"
    LEFT = "L"
    RIGHT = "R"

@dataclass
class MoveValues:
    left: int = INFINITY
    right: int = INFINITY
    up: int = INFINITY
    down: int = INFINITY

    def step(self) -> Step:
        values = {
            Step.LEFT: self.left,
            Step.RIGHT: self.right,
            Step.UP: self.up,
            Step.DOWN: self.down,
        }
        current_min = 0
        next_step = None
        for k, v in values.items():
            if current_min == 0 and v > 0:
                current_min = v
                next_step = k
                continue
            if current_min > v > 0:
                current_min = v
                next_step = k
        if next_step is None:
            raise ValueError("next_step must be defined")
        return next_step


@dataclass
class Maze:
    id: int
    grid: nx.Graph
    end_location: tuple[int, int]
    robot_location: tuple[int, int] = (0,0)
    path: deque[Step] = field(default_factory=deque)

    def move(self, direction: Step) -> None:
        current_node = self.grid[self.robot_location]
        y, x = self.robot_location
        poss_moves = self.next_moves
        self.path.append(direction)

        if direction == Step.UP and poss_moves.up < INFINITY:
            self.robot_location = (y - 1, x)
            return
        if direction == Step.DOWN and poss_moves.down < INFINITY:
            self.robot_location = (y + 1, x)
            return
        if direction == Step.LEFT and poss_moves.left < INFINITY:
            self.robot_location = (y, x - 1)
            return
        if direction == Step.RIGHT and poss_moves.right < INFINITY:
            self.robot_location = (y, x + 1)
            return

    @property
    def next_moves(self) -> MoveValues:
        current_node = self.grid[self.robot_location]
        y, x = self.robot_location
        adjacent = MoveValues()
        left = (y, x - 1)
        if self.grid.has_edge(self.robot_location, left):
            adjacent.left = self.grid.get_edge_data(self.robot_location, left)["distance"]
        right = (y, x + 1)
        if self.grid.has_edge(self.robot_location, right):
            adjacent.right = self.grid.get_edge_data(self.robot_location, right)["distance"]
        up = (y - 1, x)
        if self.grid.has_edge(self.robot_location, up):
            adjacent.up = self.grid.get_edge_data(self.robot_location, up)["distance"]
        down = (y + 1, x)
        if self.grid.has_edge(self.robot_location, down):
            adjacent.down = self.grid.get_edge_data(self.robot_location, down)["distance"]
        return adjacent


    @property
    def at_destination(self) -> bool:
        return self.end_location[0] == self.robot_location[0] and self.end_location[1] == self.robot_location[1]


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
                        left = None if x - 1 < 0 else maze_detail[y][x - 1]
                        if left is not None  and left != '#':
                            start = (y,x)
                            end = (y, x - 1)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
                        right = None if x + 1 > row_length - 1 else maze_detail[y][x + 1]
                        if right is not None and right != '#':
                            start = (y,x)
                            end = (y, x + 1)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
                        down = None if y + 1 > len(maze_detail) - 1 else maze_detail[y + 1][x]
                        if down is not None and down != '#':
                            start = (y,x)
                            end = (y + 1, x)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
                        up = None if y - 1 < 0 else maze_detail[y - 1][x]
                        if up is not None and up != '#':
                            start = (y,x)
                            end = (y - 1, x)
                            current_graph.add_edge(start, end, distance=manhattan_distance(start, end_node))
            simply_mazes.append(Maze(id=maze_index, grid=current_graph, end_location=end_node))
        parsed[region_index] = MazeRegion(simply_mazes)
    return parsed

def next_move(mazes: list[Maze]) -> Step:
    values = MoveValues(left=0, right=0, up=0, down=0)
    for index, maze in enumerate(mazes):
        can_moves = maze.next_moves
        values.left += 0 if can_moves.left == INFINITY else can_moves.left
        values.right += 0 if can_moves.right == INFINITY else can_moves.right
        values.up += 0 if can_moves.up == INFINITY else can_moves.up
        values.down += 0 if can_moves.down == INFINITY else can_moves.down
    return values.step()


def part2_solve(input_data:str) -> int:
    for region_id, region_mazes in parse_mazes(input_data).items():
        # heap = [(0,0)]
        heap = []
        while True:
            if all([z.at_destination for z in region_mazes.mazes]):
                break
            next_step = ic(next_move(region_mazes.mazes))
            for m in region_mazes.mazes:
                m.move(next_step)

            # current_location = heapq.heappop(heap)
            # if current_location
        # while current_x < end_x and current_y < end_y:
        #     for maze in region_mazes:
        #         start_point = np.array([current_x, current_y])
        #         end_point = np.array([end_x, end_y])
        #         man_dist = np.linalg.norm(start_point - end_point, ord=1)
        #     break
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