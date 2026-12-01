import math
from typing import Tuple, Counter

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()

# number1, spacer, number2 = parse('{:d}{:s}{:d}', input_line)

def parse_instruction(instruction: str) -> Tuple[int, int]:
    direction = -1 if instruction[0:1] == 'L' else 1
    return (
        direction,
        int(instruction[1:])
    )

def solve(input_ids: list[str], order_by_fn: Callable[[int, int], [int, int]]) -> int:
    counts = Counter([int(z) for z in input_ids])
    top_ids = []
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
