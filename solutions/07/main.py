#!/usr/bin/env python3

from sys import stdin
import re

is_at = "(?P<item>\w+) is at (?P<coord1>\d+),(?P<coord2>\d+)"
between = "(?P<item>\w+) is between (?P<first>\w+) and (?P<second>\w+)"
distance = "(?P<item>\w+) is (?P<first>[+-]\d+),(?P<second>[+-]\d+) from (?P<from>\w+)"
target = 'SHOVEL'


def solve() -> None:
    input = stdin.read().splitlines()
    coords = {}
    i, l = 0, len(input)
    while len(input) > 0 and i < l*100:
        i += 1
        line = input.pop(0)
        at = re.match(is_at, line)
        if at is not None:
            node, x, y = at.groups()
            # print("is at", at.groups())
            coords[node] = (int(x), int(y))
            continue

        tween = re.match(between, line)
        if tween is not None:
            # print("is between", tween.groups())
            node, between_x, between_y = tween.groups()
            if coords.get(between_x, None) is None or coords.get(between_y, None) is None:
                input.append(line)
                continue

            x1, y1 = coords[between_x]
            x2, y2 = coords[between_y]
            coords[node] = (int((x1+x2) / 2),
                            int((y1+y2) / 2))
            continue

        dist = re.match(distance, line)
        if dist is not None:
            # print("is from", dist.groups())
            node, x, y, other = dist.groups()
            if coords.get(other, None) is None:
                input.append(line)
                continue

            x1, y1 = coords[other]
            coords[node] = (int(x)+x1, int(y)+y1)
            continue
    print(coords[target])


if __name__ == '__main__':
    solve()
