from collections import Counter, deque

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()



def part1_solve(input_text: str, program_text: str) -> int:
    waypoints =  deque(program_text)
    current_position = 0
    while len(waypoints) > 0:
        current_position += 1
        current_waypoint = waypoints.popleft()
        current_item = input_text[current_position % len(input_text)]
        while current_item != current_waypoint:
            current_position += 1
            current_item = input_text[current_position % len(input_text)]
    return current_position


def part2_solve(input_text: str, program_text: str) -> int:
    program_chars =  Counter(program_text)
    ordered = deque(reversed(input_text[1:]))

    lookup_table = {}
    for start in input_text:
        next_elements = deque(input_text)
        while len(next_elements) > 0:
            next_element = next_elements.popleft()
            start_pos = input_text.index(start)
            if start_pos > 0:
                input_text =  input_text[start_pos:] + input_text[:start_pos]
            dist = part1_solve(input_text, f'{next_element}')
            lookup_table[(start, next_element)] = dist

    start_char = "r"
    distance = program_chars[start_char] * len(input_text)
    while len(ordered) > 0:
        current_item = ordered.popleft()
        found_chars = program_chars[current_item]
        if found_chars > 0:
            gap_size = lookup_table[(start_char, current_item)]
            distance += gap_size
            distance += (found_chars - 1) * len(input_text)
            start_char = current_item
            continue
    return distance


def main() -> None:
    puzzle = Puzzle(year=2026, day=2)
    data = puzzle.input_data
    input_options = "roygbv"

    # for original, expected in [("rybryb", 32), ("vrvbvg", 33)]:
    #     if expected == ic(part2_solve(input_options, original)):
    #         print("Correct")

    ic(part2_solve(input_options, data))


if __name__ == '__main__':
    main()
