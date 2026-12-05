import itertools
import math

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()

def parse_buttons(available_buttons: str) -> list[str]:
    return available_buttons.split(' ')

def remove_brackets(button: str) -> str:
    return button.replace('[', '').replace(']', '')

def multiply(input_value: int, button_text: str) -> int:
    value = int(remove_brackets(button_text).replace('*', '').strip())
    if input_value == 0:
        return 0
    return value * input_value

def divide(input_value: int, button_text: str) -> int:
    value = int(remove_brackets(button_text).replace('/', '').strip())
    if input_value == 0:
        return 0
    return math.floor(input_value / value)

def enter_value(input_value: int, button_text: str) -> int:
    value = int(remove_brackets(button_text))
    if input_value == 0:
        return value
    return int(str(input_value) + str(value))

def replace_value(input_value: int, button_text: str) -> int:
    values = remove_brackets(button_text).split('->')
    return int(str(input_value).replace(values[0], values[1]))

def oct_value(input_value: int, button_text: str) -> int:
    as_text = oct(input_value)[2:]
    return int(as_text)

def bksp_value(input_value: int, button_text: str) -> int:
    text_value = str(input_value)
    if len(text_value) == 1:
        return 0
    return int(text_value[:len(text_value) - 1])

def get_actions(available_buttons: list[str]) -> dict:
    actions = {}  # type: ignore[var-annotated]
    for button in available_buttons:
        if button.find('*') > -1:
            actions.setdefault(button, lambda z, x: multiply(z, x))
            continue
        if button.find('/') > -1:
            actions.setdefault(button, lambda z, x: divide(z, x))
            continue
        if button.find('>') > -1:
            actions.setdefault(button, lambda z, x: replace_value(z, x))
            continue
        if button.find('oct') > -1:
            actions.setdefault(button, lambda z, x: oct_value(z, x))
            continue
        if button.find('bksp') > -1:
            actions.setdefault(button, lambda z, x: bksp_value(z, x))
            continue
        actions.setdefault(button, lambda z, x: enter_value(z, x))
    return actions

def start_numbers(button_actions: dict) -> set:
    current_numbers = set()
    for button_text, button_action in button_actions.items():
        if button_action(0, button_text) > 0:
            current_numbers.add(button_text)
    return current_numbers

def part1_solve(button_actions: dict, max_size: int) -> set[int]:
    button_press_combos = []
    for start_number in start_numbers(button_actions):
        button_press_combos.append([start_number])
        current_length = 2
        while current_length <= max_size:
            poss_key_combo = itertools.product(button_actions.keys(), repeat=current_length)
            for current_key_combo in poss_key_combo:
                if current_key_combo[0] == start_number:
                    button_press_combos.append(current_key_combo)  # type: ignore[arg-type]
            current_length += 1
    unique_results = set()
    for button_press_set in button_press_combos:
        current_value = 0
        for button_press in button_press_set:
            current_value = button_actions[button_press](current_value, button_press)
        unique_results.add(current_value)
    return unique_results

def part2_solve(button_actions: dict, max_value: int = 9999) -> set[int]:

    current_set = part1_solve(button_actions, 3) # start with results before
    while True:
        new_vals = set()
        for start_val in current_set:
            for button_name, button_fn in button_actions.items(): # keep running actions
                next_val = button_fn(start_val, button_name)
                if next_val not in current_set and next_val <= max_value: # if the value is new and less than max add it to seen
                    new_vals.add(next_val)
        if len(new_vals) == 0: # no new values were added
            break
        current_set.update(new_vals)
    return current_set

def main() -> None:
    puzzle = Puzzle(year=2026, day=5)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data

    ic(sum([z for z in part1_solve(get_actions(parse_buttons(example_data)), 3)]))
    ic(sum([z for z in part1_solve(get_actions(parse_buttons(data)), 3)]))

    ic(sum([z for z in part2_solve(get_actions(parse_buttons(example_data)))]))
    ic(sum([z for z in part2_solve(get_actions(parse_buttons(data)))]))


if __name__ == '__main__':
    main()
