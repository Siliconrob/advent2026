import math
from collections.abc import Callable
from typing import Counter, Any

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()

def solve(input_ids: list[str], order_by_fn: Callable[tuple[int, int], Any]) -> int:
    counts = Counter([int(z) for z in input_ids])
    top_ids: list[int] = []
    for k, v in sorted(counts.items(), key=order_by_fn):
        if len(top_ids) == 3:
            break
        top_ids.append(k)
    return math.prod(top_ids)


def part1_solve(input_ids: list[str]) -> int:
    return solve(input_ids, lambda z: -z[1])


def part2_solve(input_ids: list[str]) -> int:
    return solve(input_ids, lambda z: z[1])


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
