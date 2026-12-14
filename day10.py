import enum
import heapq
import math
from collections import deque
from dataclasses import dataclass, field
from heapq import heappush, heappop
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

    def next(self, no_move_value: int = 0) -> dict[Step, int]:
        return {
            Step.LEFT: no_move_value if self.left == INFINITY else self.left + no_move_value,
            Step.RIGHT: no_move_value if self.right == INFINITY else self.right + no_move_value,
            Step.UP: no_move_value if self.up == INFINITY else self.up + no_move_value,
            Step.DOWN: no_move_value if self.down == INFINITY else self.down + no_move_value,
        }

        # current_min = 0
        # next_step = None
        # for k, v in values.items():
        #     if current_min == 0 and v > 0:
        #         current_min = v
        #         next_step = k
        #         continue
        #     if current_min > v > 0:
        #         current_min = v
        #         next_step = k
        # if next_step is None:
        #     raise ValueError("next_step must be defined")
        # return next_step


@dataclass
class MazeSearch:
    id: int
    end_location: tuple[int, int]
    current_location: tuple[int, int] = (0,0)
    # path: deque() = field(default_factory=deque)

    @property
    def manhattan_distance(self) -> int:

        current_y, current_x = self.current_location
        end_y, end_x = self.end_location
        if current_y < 0:
            return INFINITY
        if current_y > end_y:
            return INFINITY
        if current_x < 0:
            return INFINITY
        if current_x > end_x:
            return INFINITY
        return abs(self.current_location[0] - self.end_location[0]) + abs(self.current_location[1] - self.end_location[1])

    @property
    def at_destination(self) -> bool:
        return self.end_location[0] == self.current_location[0] and self.end_location[1] == self.current_location[1]

    def move(self, search_grid: nx.Graph, direction: Step) -> MazeSearch:
        current_node = search_grid[self.current_location]
        y, x = self.current_location
        poss_moves = self.next_moves(search_grid, y, x)
        if direction == Step.UP and poss_moves.up < INFINITY:
            self.current_location = (y - 1, x)
        if direction == Step.DOWN and poss_moves.down < INFINITY:
            self.current_location = (y + 1, x)
        if direction == Step.LEFT and poss_moves.left < INFINITY:
            self.current_location = (y, x - 1)
        if direction == Step.RIGHT and poss_moves.right < INFINITY:
            self.current_location = (y, x + 1)
        return MazeSearch(id=self.id, end_location=self.end_location, current_location=self.current_location)

    def next_moves(self, search_grid: nx.Graph, y: int, x: int) -> MoveValues:
        adjacent = MoveValues()
        left = (y, x - 1)
        if search_grid.has_edge(self.current_location, left):
            adjacent.left = search_grid.get_edge_data(self.current_location, left)["distance"]
        right = (y, x + 1)
        if search_grid.has_edge(self.current_location, right):
            adjacent.right = search_grid.get_edge_data(self.current_location, right)["distance"]
        up = (y - 1, x)
        if search_grid.has_edge(self.current_location, up):
            adjacent.up = search_grid.get_edge_data(self.current_location, up)["distance"]
        down = (y + 1, x)
        if search_grid.has_edge(self.current_location, down):
            adjacent.down = search_grid.get_edge_data(self.current_location, down)["distance"]
        return adjacent


@dataclass
class Maze:
    id: int
    grid: nx.Graph
    end_location: tuple[int, int]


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

# def next_move(mazes: list[Maze]) -> Step:
#     values = MoveValues(left=0, right=0, up=0, down=0)
#     for index, maze in enumerate(mazes):
#         can_moves = maze.next_moves
#         values.left += 0 if can_moves.left == INFINITY else can_moves.left
#         values.right += 0 if can_moves.right == INFINITY else can_moves.right
#         values.up += 0 if can_moves.up == INFINITY else can_moves.up
#         values.down += 0 if can_moves.down == INFINITY else can_moves.down
#     return values.step()


def part2_solve(input_data:str) -> int:

    region_paths = {}
    for region_id, region_mazes in parse_mazes(input_data).items():
        maze_lookups = {z.id: z.grid for z in region_mazes.mazes }
        goal = region_mazes.mazes[0].end_location
        heap = []  # type: ignore[var-annotated]
        path = ''
        initial_searches = [MazeSearch(id=z.id, end_location=goal) for z in region_mazes.mazes]
        start_score = sum([z.manhattan_distance for z in initial_searches])
        heappush(heap, (start_score, (path, initial_searches)))
        while True:
            search_score, item = heappop(heap)
            current_path, current_searches = item
            ic(current_path)
            if all([z.at_destination for z in current_searches]):
                region_paths[region_id] = current_path
                break



            # for s in current_searches:
            #     maze = maze_lookups[s.id]
            #     poss_moves = s.next_moves(maze,s.current_location[0], s.current_location[1])
            #     new_searches = {
            #         Step.LEFT: poss_moves.left + search_score,
            #         Step.RIGHT: poss_moves.right + search_score,
            #         Step.UP: poss_moves.up + search_score,
            #         Step.DOWN: poss_moves.down + search_score
            #     }
            #     for next_step, score in new_searches.items():
            #         new_path = current_path + next_step
            #         moved_searches = [z.move(direction=next_step, search_grid=maze) for z in current_searches]
            #         heappush(heap, (score, (new_path, moved_searches)))

            step_scores = {}
            for _, next_step in enumerate(Step):

                for s in current_searches:
                    maze = maze_lookups[s.id]
                    poss_moves = s.next_moves(maze,s.current_location[0], s.current_location[1])
                    scores = poss_moves.next()
                    if len(step_scores.keys()) == 0:
                        step_scores.update(scores)
                    for k, v in scores.items():
                        step_scores[k] += v
                    # search_values = {
                    #     Step.LEFT: poss_moves.left + search_score,
                    #     Step.RIGHT: poss_moves.right + search_score,
                    #     Step.UP: poss_moves.up + search_score,
                    #     Step.DOWN: poss_moves.down + search_score
                    # }
                    # if search_values.get(next_step) > INFINITY:  # type: ignore[operator]
                    #     continue
                    # next_search = s.move(direction=next_step, search_grid=maze)
                    # new_searches.append((scores, next_search))
            for step, value in step_scores.items():
                new_searches = []
                new_path = current_path + step.value
                if value == 0:
                    continue
                for s in current_searches:
                    maze = maze_lookups[s.id]
                    next_search = s.move(direction=step, search_grid=maze)
                    new_searches.append(next_search)
                if len(new_searches) > 1:
                    # move_score = search_score + sum([z.manhattan_distance for z in new_searches])
                    move_score = sum([z.manhattan_distance for z in new_searches])
                    heappush(heap, (move_score, (new_path, new_searches)))
    return math.prod([len(z) for z in region_paths.values()])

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