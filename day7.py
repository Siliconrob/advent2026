import dataclasses
from collections import deque
from typing import Any
import z3  # type: ignore[import-not-found]
from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic

load_dotenv()

@dataclasses.dataclass
class Location:
    x: int
    y: int

@dataclasses.dataclass
class FromLocation:
    x_diff: int
    y_diff: int
    start_id: str

@dataclasses.dataclass
class BetweenLocations:
    start_id: str
    end_id: str
    start_location: Location | None = None
    end_location: Location | None = None


def between(pos1: Any, pos2: Any) -> Location | None:
    if not isinstance(pos1, Location) or not isinstance(pos2, Location):
        return None
    new_x = pos1.x - ((pos1.x - pos2.x) / 2)
    if pos2.x >= pos1.x:
       new_x = pos2.x - ((pos2.x - pos1.x) / 2)
    new_y = pos1.y - ((pos1.y - pos2.y) / 2)
    if pos2.y >= pos1.y:
       new_y = pos2.y - ((pos2.y - pos1.y) / 2)
    return Location(x=int(new_x), y=int(new_y))

def from_position(pos1: Any, x_diff: int, y_diff: int) -> Location | None:
    if isinstance(pos1, Location):
        return Location(x=pos1.x + x_diff, y=pos1.y + y_diff)
    return None

def parse_line(line: str) -> tuple[str,  Location | BetweenLocations | FromLocation]:
    segments = line.split('is')
    line_id = segments[0].strip()
    pos_args = [z.strip() for z in segments[1].strip().split(' ')]
    location_type = pos_args[0].strip()

    match location_type:
        case 'at':
            x, y = pos_args[1].split(',')
            return line_id, Location(int(x), int(y))
        case 'between':
            return line_id, BetweenLocations(start_id=pos_args[1], end_id=pos_args[3])
        case _:
            from_id = pos_args[2].strip()
            x, y = pos_args[0].split(',')
            return line_id, FromLocation(x_diff=int(x), y_diff=int(y), start_id=from_id)




def part1_solve(input_lines: list[str], shovel_id: str = 'SHOVEL') -> Location:
    the_map = {}
    for line in input_lines:
        new_id, details = parse_line(line)
        the_map[new_id] = details
    shovel_location = the_map[shovel_id]
    current_search = deque()  # type: ignore[var-annotated]
    if isinstance(shovel_location, Location):
        return shovel_location
    if isinstance(shovel_location, BetweenLocations):
        current_search.append(shovel_location.start_id)
        current_search.append(shovel_location.end_id)
    else:
        current_search.append(shovel_location.start_id)
    while len(current_search) > 0:
        current_id = current_search.pop()
        map_operation = the_map[current_id]
        if isinstance(map_operation, Location):
            continue

        if isinstance(map_operation, FromLocation):
            poss_location = from_position(the_map[map_operation.start_id], map_operation.x_diff, map_operation.y_diff)
            if isinstance(poss_location,Location):
                the_map[current_id] = poss_location
                continue
            current_search.append(current_id)
            current_search.append(map_operation.start_id)
        if isinstance(map_operation, BetweenLocations):
            start, end = the_map[map_operation.start_id], the_map[map_operation.end_id]
            poss_location = between(start, end)
            if isinstance(poss_location,Location):
                the_map[current_id] = poss_location
                continue
            current_search.append(current_id)
            if isinstance(start, Location):
                current_search.append(map_operation.end_id)
            if isinstance(start, FromLocation):
                current_search.append(map_operation.start_id)
                current_search.append(start.start_id)
            if isinstance(start, BetweenLocations):
                current_search.append(map_operation.start_id)
                current_search.append(start.start_id)
                current_search.append(start.end_id)
            if isinstance(end, Location):
                current_search.append(map_operation.start_id)
            if isinstance(end, FromLocation):
                current_search.append(map_operation.end_id)
                current_search.append(end.start_id)
            if isinstance(end, BetweenLocations):
                current_search.append(map_operation.end_id)
                current_search.append(end.start_id)
                current_search.append(end.end_id)
    if isinstance(shovel_location, BetweenLocations):
        pos1 = the_map[shovel_location.start_id]
        pos2 = the_map[shovel_location.end_id]
        return between(pos1, pos2)  # type: ignore[arg-type,arg-type]
    pos1 = the_map[shovel_location.start_id]
    return from_position(pos1, shovel_location.x_diff, shovel_location.y_diff)


def part2_solve(input_lines: list[str], target_id: str = 'X') -> tuple[int, int]:
    solver = z3.Solver() # relying on the z3 theorem prover here because this is a set of equations and sympy does this badly
    points: dict[str, tuple[z3.Real, z3.Real]] = {}
    for line in input_lines:
        new_id, details = parse_line(line)
        new_point = points.setdefault(new_id, (z3.Real(f"{new_id}_x"), z3.Real(f"{new_id}_y")))
        if isinstance(details, Location):
            solver.add(new_point[0] == details.x, new_point[1] == details.y) # exact point equation
        if isinstance(details, BetweenLocations):
            start = points.setdefault(details.start_id, (z3.Real(f"{details.start_id}_x"), z3.Real(f"{details.start_id}_y")))
            end = points.setdefault(details.end_id,(z3.Real(f"{details.end_id}_x"), z3.Real(f"{details.end_id}_y")))
            solver.add(end[0] - new_point[0] == new_point[0] - start[0],end[1] - new_point[1] == new_point[1] - start[1]) # between points equation
        if isinstance(details, FromLocation):
            from_location = points.setdefault(details.start_id, (z3.Real(f"{details.start_id}_x"), z3.Real(f"{details.start_id}_y")))
            solver.add(new_point[0] == from_location[0] + details.x_diff, new_point[1] == from_location[1] + details.y_diff) # from location equation

    assert solver.check() == z3.sat
    model = solver.model()
    return model[points[target_id][0]], model[points[target_id][1]]


def main() -> None:
    puzzle = Puzzle(year=2026, day=7)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()
    #
    # ic(part1_solve(example_data))
    # ic(part1_solve(puzzle.input_data.splitlines()))

    example_data.append("G is +7,-216 from X")
    # ic(part2_solve(example_data))
    ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
