#!/usr/bin/env python3

from sys import stdin
import re

addition = "acc = acc \\+ (?P<addition>[-]?\d+)(?P<condition>( if acc [<>] [-]?\d*)*)"
subtraction = "acc = (?P<sub>[-]?\d+) - acc(?P<condition>( if acc [<>] [-]?\d*)*)"


def part_1(input, start=2026):
    for instruction in input:
        add = re.match(addition, instruction)
        if add:
            addent, cond, _ = add.groups()
            cond = cond.split(" if acc ")[1] if cond else None
            if cond and cond[0] == '<' and start >= int(cond[2:]):
                continue
            if cond and cond[0] == '>' and start <= int(cond[2:]):
                continue
            start += int(addent)
            continue
        sub = re.match(subtraction, instruction)
        if sub:
            to_remove, cond, _ = sub.groups()
            cond = cond.split(" if acc ")[1] if cond else None
            if cond and cond[0] == '<' and start >= int(cond[2:]):
                continue
            if cond and cond[0] == '>' and start <= int(cond[2:]):
                continue
            start = int(to_remove) - start
            continue
    return start


def _merge_ranges(ranges: list) -> list:
    merged = []
    for a, b in sorted(ranges):
        if merged and a <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged


def part_2(input, start=2026):
    bound = 10**30
    ranges = [(start, start)]
    for instruction in input[::-1]:
        add, x, cond, y = None, None, None, None
        if re.match(addition, instruction):
            addent, c, _ = re.match(addition, instruction).groups()
            c = c.split(" if acc ")[1] if c else None
            cond = c[0] if c else None
            y = int(c[2:]) if cond else None
            x = int(addent)
            add = True
        if re.match(subtraction, instruction):
            to_remove, c, _ = re.match(subtraction, instruction).groups()
            c = c.split(" if acc ")[1] if c else None
            cond = c[0] if c else None
            y = int(c[2:]) if cond else None
            x = int(to_remove)
            add = False

        lo_c, hi_c = -bound, bound
        if cond == "<":
            hi_c = y - 1
        elif cond == ">":
            lo_c = y + 1
        found = []
        for a, b in ranges:
            pa, pb = (a - x, b - x) if add else (x - b, x - a)
            if max(pa, lo_c) <= min(pb, hi_c):
                found.append((max(pa, lo_c), min(pb, hi_c)))
            if cond == "<" and max(a, y) <= b:
                found.append((max(a, y), b))
            if cond == ">" and a <= min(b, y):
                found.append((a, min(b, y)))
        ranges = _merge_ranges(found)
    return sum(b - a + 1 for a, b in ranges)


def solve() -> None:
    input = stdin.read().splitlines()
    print(part_1(input))
    print(part_2(input))


if __name__ == '__main__':
    solve()
