from typing import Tuple
from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic
from parse import parse
import pandas
import sqlite3

load_dotenv()

# number1, spacer, number2 = parse('{:d}{:s}{:d}', input_line)

def parse_instruction(instruction: str) -> Tuple[int, int]:
    direction = -1 if instruction[0:1] == 'L' else 1
    return (
        direction,
        int(instruction[1:])
    )


def part1_solve(start_pos: int, instructions: list[str]) -> int:
    zero_counts = 0
    current_pos = start_pos
    for instruction in instructions:
        results = ic(parse_instruction(instruction))
        current_pos = (current_pos + results[0] * results[1]) % 100
        current_pos = abs(current_pos)
        if current_pos == 0:
            zero_counts += 1
    return zero_counts


def part2_solve(start_pos: int, instructions: list[str]) -> int:
    zero_counts = 0
    current_pos = start_pos
    for instruction in instructions:
        results = ic(parse_instruction(instruction))
        move = results[0] * results[1]
        q, r = divmod(move, results[0] * 100)
        zero_counts += q
        for i in range(abs(r)):
            current_pos += results[0]
            zero_counts += current_pos % 100 == 0
        current_pos += zero_counts % 100 == 0
    return zero_counts


def main() -> None:
    puzzle = Puzzle(year=2025, day=1)
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()
    start_position = 50
    ic(part1_solve(start_position, example_data))
    ic(part1_solve(start_position, puzzle.input_data.splitlines()))

    ic(part2_solve(start_position, example_data))
    ic(part2_solve(start_position, puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
