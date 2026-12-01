import math
from typing import Counter, Any

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()

def part1_solve(input_ids: list[str]) -> int:
    counts = Counter([int(z) for z in input_ids])
    return math.prod([k for k, v in counts.most_common()[0:3]])


def part2_solve(input_ids: list[str]) -> int:
    counts = Counter([int(z) for z in input_ids])
    return math.prod([k for k, v in counts.most_common()[-3:]])


def main() -> None:
    puzzle = Puzzle(year=2026, day=1)
    # example = puzzle.examples.pop()
    # example_data = example.input_data.splitlines()
    # ic(part1_solve(example_data))
    # ic(part2_solve(example_data))

    puzzle_data = puzzle.input_data.splitlines()
    ic(part1_solve(puzzle_data))
    ic(part2_solve(puzzle_data))

if __name__ == '__main__':
    main()
