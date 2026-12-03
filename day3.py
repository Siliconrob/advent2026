import dataclasses
import itertools

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic
from parse import parse  # type: ignore[import-untyped]

load_dotenv()

@dataclasses.dataclass(frozen=True,kw_only=True)
class Point:
    x: int
    y: int

@dataclasses.dataclass(frozen=True, kw_only=True)
class Square:
    top_left: Point
    top_right: Point
    bottom_left: Point
    bottom_right: Point

    @property
    def unique_id(self) -> tuple[tuple[int, int], ...]:
        return tuple(sorted(((self.top_left.x, self.top_left.y),
                                  (self.top_right.x, self.top_right.y),
                                  (self.bottom_left.x, self.bottom_left.y),
                                  (self.bottom_right.x, self.bottom_right.y))))

def get_trees(input_lines: list[str]) -> set:
    all_tree_locations = set()
    marker = '#'
    for y, line in enumerate(input_lines):
        for x, text_item in enumerate(line):
            if text_item  == marker:
                all_tree_locations.add((x, y))
    return all_tree_locations


def part1_solve(input_lines: list[str]) -> int:
    all_tree_locations = get_trees(input_lines)
    max_tree_x_location = max([x for x, y in all_tree_locations])
    squares = []
    for location in all_tree_locations:
        current_x, current_y = location
        top_left = Point(x=current_x, y=current_y)
        for next_x in range(current_x + 1, max_tree_x_location + 1):
            if (next_x, current_y) not in all_tree_locations:
                continue
            top_right = Point(x=next_x, y=current_y)
            next_y = current_y + (next_x - current_x)
            if (next_x, next_y) not in all_tree_locations:
                continue
            bottom_right = Point(x=next_x, y=next_y)
            if (current_x, next_y) not in all_tree_locations:
                continue
            bottom_left = Point(x=current_x, y=next_y)
            squares.append(Square(top_left=top_left, top_right=top_right, bottom_left=bottom_left, bottom_right=bottom_right))
    return len(squares)

def part2_solve(input_lines: list[str]) -> int:
    rotated_squares = set()
    all_tree_points = set()
    for x, y in get_trees(input_lines):
        all_tree_points.add(Point(x=x, y=y))
    for point1, point2 in itertools.combinations(all_tree_points, 2): # Two points make a line
        rotate_distance_x = point2.x - point1.x # compute distance can't use single line distance because of rotation
        rotate_distance_y = point2.y - point1.y
        point3 = Point(x=point1.x + rotate_distance_y, y=point1.y - rotate_distance_x) # each new point flips the distance change on it's axis x and y
        point4 = Point(x=point2.x + rotate_distance_y, y=point2.y - rotate_distance_x)
        if point3 in all_tree_points and point4 in all_tree_points:
            # need a unique id for each entry and dataclass computes a sorted list of tuples to do that
            rotated_squares.add(Square(top_left=point1, top_right=point2, bottom_left=point3, bottom_right=point4).unique_id)
    return len(rotated_squares)


def main() -> None:
    puzzle = Puzzle(year=2026, day=3)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()


    example_data = ["#..#",
                    ".##.#",
                    "##.##",
                    ".#.#.",
                    ".##.#"]

    # example_data = ["#...#..",
    #                 ".......",
    #                 "..#...#",
    #                 ".......",
    #                 "#...#..",
    #                 ".......",
    #                 "..#...#"]


    # example_data = ["#.#.#",
    #                 ".....",
    #                 "#.#.#",
    #                 ".....",
    #                 "#.#.#"]

    # example_data = [".##..",
    #                 ".##.#",
    #                 ".....",
    #                 "#.##.",
    #                 "..##."]


    # example_data = ["#####",
    #                 "#####",
    #                 "#####",
    #                 "#####",
    #                 "#####"]

    ic(part1_solve(example_data))
    ic(part1_solve(puzzle.input_data.splitlines()))

    example_data = ["#.###",
                    ".##.#",
                    "##.##",
                    ".#.#.",
                    ".##.#"]

    ic(part2_solve(example_data))
    ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
