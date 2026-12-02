from collections import Counter, deque
from itertools import cycle
from typing import Tuple
import more_itertools
import networkx
from aocd.models import Puzzle
from icecream import ic
from dotenv import load_dotenv

load_dotenv()



def part1_solve(input_text: str, program_text: str) -> int:
    waypoints =  deque(program_text)
    current_position = 0
    while len(waypoints) > 0:
        current_position += 1
        current_waypoint = waypoints.popleft()
        current_item = ic(input_text[current_position % len(input_text)])
        while current_item != current_waypoint:
            current_position += 1
            current_item = ic(input_text[current_position % len(input_text)])
    return current_position


def part2_solve(input_text: str, program_text: str) -> int:
    program_chars =  Counter(program_text)
    ordered = deque(reversed(input_text[1:]))

    lookup_table = {("r", "v"): 5,
                    ("r", "b"): 4,
                    ("r", "g"): 3,
                    ("r", "y"): 2,
                    ("r", "o"): 1,
                    ("v", "b"): 5,
                    ("v", "g"): 4,
                    ("v", "y"): 3,
                    ("v", "o"): 2,
                    ("v", "r"): 1,
                    ("b", "g"): 5,
                    ("b", "y"): 4,
                    ("b", "o"): 3,
                    ("b", "r"): 2,
                    ("b", "v"): 1,
                    ("g", "y"): 5,
                    ("g", "o"): 4,
                    ("g", "r"): 3,
                    ("g", "v"): 2,
                    ("g", "b"): 1,
                    ("y", "o"): 5,
                    ("y", "r"): 4,
                    ("y", "v"): 3,
                    ("y", "b"): 2,
                    ("y", "g"): 1,
                    ("o", "r"): 5,
                    ("o", "v"): 4,
                    ("o", "b"): 3,
                    ("o", "g"): 2,
                    ("o", "y"): 1,
                    }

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

    for original, expected in [("rybryb", 32), ("vrvbvg", 33)]:
        if expected == ic(part2_solve(input_options, original)):
            print(expected)

    ic(part2_solve(input_options, data))


if __name__ == '__main__':
    main()
