#!/usr/bin/env python3

from sys import stdin
import re
from z3 import Optimize, Real, sat

is_at = "(?P<item>\w+) is at (?P<coord1>\d+),(?P<coord2>\d+)"
between = "(?P<item>\w+) is between (?P<first>\w+) and (?P<second>\w+)"
distance = "(?P<item>\w+) is (?P<first>[+-]\d+),(?P<second>[+-]\d+) from (?P<from>\w+)"


def find_point(input, target):
    solver = Optimize()
    vars = {}

    def point(name):
        if name not in vars:
            vars[name] = (Real(f"{name}_x"), Real(f"{name}_y"))
        return vars[name]
    for line in input:
        at = re.match(is_at, line)
        if at is not None:
            node, x, y = at.groups()
            var_x, var_y = point(node)
            solver.add(var_x == int(x))
            solver.add(var_y == int(y))
            continue

        tween = re.match(between, line)
        if tween is not None:
            second, first, third = tween.groups()
            # second.x = (first.x+third.x)/2
            # first.x = (2*second.x-third.x)/2
            # third.x = (2*second.x-first.x)/2
            var_first_x, var_first_y = point(first)
            var_second_x, var_second_y = point(second)
            var_third_x, var_third_y = point(third)
            solver.add(var_second_x == (var_first_x+var_third_x)/2)
            solver.add(var_second_y == (var_first_y+var_third_y)/2)
            continue

        dist = re.match(distance, line)
        if dist is not None:
            # A is +2,-3 from B
            # A.x = x + B.x
            # B.x = A.x - x
            first, x, y, second = dist.groups()
            var_first_x, var_first_y = point(first)
            var_second_x, var_second_y = point(second)
            solver.add(var_first_x == (int(x)+var_second_x))
            solver.add(var_first_y == (int(y)+var_second_y))
            continue

    if (solver.check() == sat):
        m = solver.model()
        x, y = point(target)
        return f"{m.eval(x)},{m.eval(y)}"


def solve() -> None:
    input = stdin.read().splitlines()
    print(find_point(input, target='SHOVEL'))
    print(find_point(input, target='X'))


if __name__ == '__main__':
    solve()
