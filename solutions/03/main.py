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
    return sum([sum([sum([num_squares(input, x, y, dx, dy) for dx, dy in [(1, 1), (1, -1), (-1, 1), (-1, -1)] if input[x][y] == '#']) for y in range(len(input[x]))]) for x in range(len(input))])/4


# (x, y)
# (x+dx,    y+dy)
# (x+dx-dy, y+dy+dx)
# (x-dy,    y+dx)

def is_hashtag(input, x, y):
    return x >= 0 and x < len(input) and y >= 0 and y < len(input[0]) and input[x][y] == '#'


def part_2(input):
    cnt = 0
    for x in range(len(input)):
        for y in range(len(input[x])):
            if not input[x][y] == '#':
                continue
            for dx in range(1, len(input)):
                for dy in range(1, len(input)):
                    if is_hashtag(input, x+dx, y+dy) and is_hashtag(input, x+dx-dy, y+dx+dy) and is_hashtag(input, x-dy, y+dx):
                        cnt += 1

    return cnt


def solve() -> None:
    input = stdin.read().splitlines()
    print(int(part_1(input)))
    print(int(part_1(input)) + part_2(input))


if __name__ == '__main__':
    solve()
