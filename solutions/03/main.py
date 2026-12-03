#!/usr/bin/env python3

from sys import stdin


def num_squares(input, x, y, dx, dy):
    cnt, offset = 0, 1
    while x + (offset*dx) >= 0 and x + (offset*dx) < len(input) and y + (offset*dy) >= 0 and y + (offset*dy) < len(input[0]):
        if input[x+offset*dx][y] == '#' and input[x][y+offset*dy] == '#' and input[x+offset*dx][y+offset*dy] == '#':
            cnt += 1
        offset += 1
    return cnt


def part_1(input):
    x, y = 2, 1
    return sum([sum([sum([num_squares(input, x, y, dx, dy) for dx, dy in [(1, 1), (1, -1), (-1, 1), (-1, -1)] if input[x][y] == '#']) for y in range(len(input[x]))]) for x in range(len(input))])/4


def solve() -> None:
    input = stdin.read().splitlines()
    print(int(part_1(input)))


if __name__ == '__main__':
    solve()
