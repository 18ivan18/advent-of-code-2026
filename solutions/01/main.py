#!/usr/bin/env python3

from sys import stdin
from collections import Counter
from functools import reduce

most_common_part_1 = 3
least_common_part_2 = 3


def solve() -> None:
    input = stdin.read().splitlines()
    part_1 = reduce(lambda result, current: result *
                    current[0], Counter([int(x) for x in input]).most_common(most_common_part_1), 1)

    part_2 = reduce(lambda result, current: result *
                    current[0], Counter([int(x) for x in input]).most_common()[-least_common_part_2:], 1)

    print(part_1)
    print(part_2)


if __name__ == '__main__':
    solve()
