import itertools

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()


def find_min_instruction(input_line: str) -> str:
    any_char = '?'
    input_length = len(input_line)
    alphabet = set(list(input_line))
    alphabet.discard(any_char)
    if len(alphabet) == 0:
        return ' '
    if len(alphabet) == 1:
        return alphabet.pop()

    matchup = list(input_line)
    min_length = len(alphabet)
    current_length = len(alphabet)
    while current_length <= input_length:
        results = itertools.product(alphabet, repeat=current_length) # this is ok when instruction sizes are small otherwise guess the start point
        for result in results:
            if len(set(result)) < min_length:
                continue
            segment = list(result)
            while len(segment) < input_length:
                segment += segment
            segment = segment[:input_length]
            for old, new in zip(matchup, segment):
                if old == any_char:
                    continue
                if old != new:
                    break
            else:
                return ''.join(result)
        current_length += 1
    return ''

def part1_solve(input_lines: list[str]) -> int:
    parsed_lines = []
    for line in input_lines:
        sample_inst = find_min_instruction(line)
        parsed_lines.append((line, len(sample_inst)))
    return sum([z[1] for z in parsed_lines])

# Brute force takes forever, guessed ahead to start and let it start from there
def part2_solve(input_lines: list[str]) -> int:
    single_line = "".join(input_lines)
    # min_instruction = find_min_instruction(single_line)
    # return len(min_instruction)

    min_instruction = efficient_min_instruction(single_line)
    return min_instruction


def efficient_min_instruction(input_line: str) -> int:
    max_length = len(input_line) + 1
    all_valid_instruction_lengths = [z for z in range(1, max_length) if is_valid_instruction_available(input_line, z)]
    return min(all_valid_instruction_lengths)

# Reddit help for tractable check of the instructions
def is_valid_instruction_available(input_line: str, length: int) -> bool:
    any_char = '?'
    instructions = [any_char] * length
    for current_index, current_char in enumerate(input_line):
        if current_char == any_char:
            continue
        wrapped_index = current_index % len(instructions)
        if instructions[wrapped_index] == any_char:
            instructions[wrapped_index] = current_char
        if instructions[wrapped_index] != current_char:
            return False #first mismatch abandon instruction
    return True # instruction can hold the entire segment and has no mismatches


def main() -> None:
    puzzle = Puzzle(year=2026, day=4)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    ic(part1_solve(example_data))
    ic(part1_solve(puzzle.input_data.splitlines()))

    example_data2 = ["rro??",
                    "?g",
                    "?g???",
                    "??r?????",
                    "??g?",
                    "??",
                    "yy?v?o",
                    "???v",
                    "b?g??",
                    "?y??v?or",
                    "????r?o",
                    "??",
                    "?????",
                    "?r??v?r"]

    ic(part2_solve(example_data2))
    ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
