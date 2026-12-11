from dataclasses import dataclass

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()


@dataclass
class ServerNode:
    id: str
    outputs: list[str]

@dataclass
class Result:
    target: str
    destination: str
    Path: str

@dataclass
class Instruction:
    expression: str
    conditional: str | None
    variable_name: str = 'acc'

    def run(self, input_value: int) -> int:
        temp_result = eval(self.expression.replace(self.variable_name, str(input_value)))
        if self.conditional is None:
            return temp_result
        if eval(self.conditional.replace(self.variable_name, str(input_value))):
            return temp_result
        return input_value


def part1_solve(input_lines: list[str], current_value: int = 2026) -> int:
    for instruction in input_lines:
        segments = instruction.split('=')[1].split('if')
        current_value = Instruction(expression=segments[0].strip(), conditional=segments[1].strip() if len(segments) > 1 else None).run(current_value)
    return current_value

def part2_solve(input_lines: list[str]) -> int:
    return 0

def main() -> None:
    puzzle = Puzzle(year=2026, day=11)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    ic(part1_solve(example_data))
    ic(part1_solve(puzzle.input_data.splitlines()))

    # ic(part2_solve(example_data2))
    # ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
