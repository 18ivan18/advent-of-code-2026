#!/usr/bin/env python3

from sys import stdin


def cost(str):
    # print(str)
    for size in range(1, len(str)):
        pattern = ['?']*size
        i, j = 0, 0
        while i < len(str):
            j = i % size
            s = str[i]
            if pattern[j] != '?' and s != '?' and pattern[j] != s:
                break
            if pattern[j] == '?':
                pattern[j] = s

            i += 1
        if i == len(str):
            return size
    return len(str)


def part_1(input):
    return sum([cost(x) for x in input])


def part_2(input):
    return cost(''.join(input))


def solve() -> None:
    input = stdin.read().splitlines()
    print(part_1(input))
    print(part_2(input))


if __name__ == '__main__':
    solve()
