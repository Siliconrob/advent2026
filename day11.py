from copy import deepcopy
from dataclasses import dataclass

from aocd.models import Puzzle
from dotenv import load_dotenv
from icecream import ic
from parse import parse
from sympy import solve, Eq, Piecewise, solveset, Reals, Symbol, Interval, oo, FiniteSet, Expr, sympify, Set
from sympy.abc import x, y

load_dotenv()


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


@dataclass
class InvertedInstruction:
    expression: str
    conditional: str | None
    variable_name: str = 'x'

    def run(self, input_value: int) -> Set:
        assignments = self.expression.strip().split(' ')
        arg1 = assignments[0].strip()
        op = assignments[1].strip()
        arg2 = assignments[2].strip()
        val1 = self.variable_name if arg1 == self.variable_name  else int(arg1)
        flipped_op = '-' if op == '+' else '+'
        val2 = self.variable_name  if arg2 == self.variable_name  else int(arg2)

        temp_results = solveset(Eq(sympify(f'{val1} {op} {val2}'), input_value), x, domain=Interval.open(-oo, oo))
        if self.conditional is not None:
            expr = self.conditional.replace(self.variable_name, str(input_value))
            if not eval(expr):
                temp_results |= FiniteSet(input_value)
        # temp_results = solveset(Eq(sympify(f'{val1} {op} {val2}'), input_value), x, domain=Interval.open(-oo, oo))
        return temp_results

        # if self.conditional is None:
        #     return temp_results
        # temp_results |= FiniteSet(int(self.conditional.split(' ')[2].strip()))
        # return temp_results


def part2_solve(input_lines: list[str], target_value: int = 2026) -> int:
    k = input_lines[-1]
    segments = k.split('=')[1].split('if')
    assignments = segments[0].strip().split(' ')
    arg1 = assignments[0].strip()
    op = assignments[1].strip()
    arg2 = assignments[2].strip()
    val1 = 'x' if arg1 == 'acc' else int(arg1)
    flipped_op = '-' if op == '+' else '+'
    val2 = 'x' if arg2 == 'acc' else int(arg2)
    z = solve(Eq(sympify( f'{val1} {op} {val2}'), target_value))
    results = FiniteSet(z.pop())

    outputs = FiniteSet()

    backset = input_lines[::-1][1:]
    for index, instruction in enumerate(backset):
        next_set = FiniteSet()
        for current_value in results:
            segments = instruction.replace('acc', 'x').split('=')[1].split('if')
            instr = InvertedInstruction(expression=segments[0].strip(),conditional=segments[1].strip() if len(segments) > 1 else None)
            output = instr.run(current_value)
            next_set |= output
        results = next_set
        if index == len(backset) - 1:
            outputs = deepcopy(results)

    valid_results = set()
    for start_value in outputs:
        if part1_solve(input_lines, start_value) == 2026:
            valid_results.add(start_value)
    return len(valid_results)

        # max_values = ic(len(results))
        # results = FiniteSet()
    # results = {2385}
    #
    # current_set = results
    # # for variable in results:
    # variable = 2385
    #
    # applied = solveset(Eq(4769 - x, variable), x, domain=Interval.open(-oo, oo))
    # not_applied = solveset(Eq(x, variable), x, domain=Interval.open(-oo, oo))
    # current_set = applied | not_applied
    #
    # new_set = FiniteSet()
    # for variable in current_set:
        # expr = Piecewise((4769 - x, x < variable), (y, True))
        # target = Symbol("target", real=True)
        # sol_x_branch = solve(Eq(4769 - x, x < variable), x)
        # sol_y_branch = solve(Eq(y, y), y)
        # for_y = solve(expr)
        #
        # # expr_sub = expr.subs(x, 2385)
        # # solveset(expr_sub, variable)
        # j = solveset(expr,  y, domain=Reals)
        #
        # new_results = solveset(Eq(expr, 2026), y, domain=Reals)
        #
        # # result = solve(Eq(4769 - x, variable))

    # possible_numbers = [[NumberRange(target_value, target_value)]]
    # for index, instruction in enumerate(input_lines[::-1]):
    #     segments = instruction.split('=')[1].split('if')
    #     conditional = segments[1].strip() if len(segments) > 1 else None
    #     expression = segments[0].strip()
    #     expression = expression.replace('+', '-') if expression.find('+') > -1 else expression.replace('-', '+')
    #     new_ranges = []
    #     for z in possible_numbers[-1]:  # type: ignore[attr-defined]
    #         if conditional is None:
    #             new_min = eval(expression.replace('acc', str(z.start)))
    #             new_max =eval(expression.replace('acc', str(z.end)))
    #             new_ranges.append(NumberRange(start=new_min, end=new_max))
    #             continue
    #         _, condition, branch_value = parse('{} {} {:d}', conditional)
    #         if condition == '<':
    #             if z.start < branch_value:
    #                 new_min = eval(expression.replace('acc', str(z.start)))
    #                 if z.end < branch_value:
    #                     new_max = eval(expression.replace('acc', str(z.end)))
    #                 else:
    #                     new_max = eval(expression.replace('acc', str(branch_value - 1)))
    #                 new_ranges.append(NumberRange(start=new_min, end=new_max))
    #                 continue
    #             new_ranges.append(NumberRange(start=z.start, end=z.end))
    #
    #
    #             continue
    #         else:
    #             if z.end > branch_value:
    #                 new_max = eval(expression.replace('acc', str(z.end)))
    #                 if z.start > branch_value:
    #                     new_min = eval(expression.replace('acc', str(z.start)))
    #                 else:
    #                     new_min = eval(expression.replace('acc', str(branch_value + 1)))
    #                 new_ranges.append(NumberRange(start=new_min, end=new_max))
    #                 continue
    #             if z.end < branch_value:
    #                 new_ranges.append(NumberRange(start=z.start, end=z.end))
    #                 continue
    #     possible_numbers.append(new_ranges)
    #
    # total_items = 0
    # for k, v in possible_numbers.items():  # type: ignore[attr-defined]
    #     if k < 0:
    #         continue
    #     total_items += len(v)
    # return total_items




def main() -> None:
    puzzle = Puzzle(year=2026, day=11)
    data = puzzle.input_data
    example = puzzle.examples.pop()
    example_data = example.input_data.splitlines()

    # ic(part1_solve(example_data))
    # ic(part1_solve(puzzle.input_data.splitlines()))

    ic(part2_solve(example_data))
    # ic(part2_solve(puzzle.input_data.splitlines()))


if __name__ == '__main__':
    main()
