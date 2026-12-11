#!/usr/bin/env python3

from sys import stdin
import re


# acc = acc + (?P<sub>.\d+) (?P<condition>[if acc [<>] (?P<cond>\d*)]*)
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


def solve() -> None:
    input = stdin.read().splitlines()
    print(part_1(input))


if __name__ == '__main__':
    solve()
