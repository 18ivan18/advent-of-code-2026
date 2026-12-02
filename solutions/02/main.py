#!/usr/bin/env python3

from sys import stdin
from collections import Counter

path = "roygbv"
distances = {'r': [(6, 'r'), (5, 'v'), (4, 'b'), (3, 'g'), (2, 'y'), (1, 'o')],
             'o': [(6, 'o'), (5, 'r'), (4, 'v'), (3, 'b'), (2, 'g'), (1, 'y')],
             'y': [(6, 'y'), (5, 'o'), (4, 'r'), (3, 'v'), (2, 'b'), (1, 'g')],
             'g': [(6, 'g'), (5, 'y'), (4, 'o'), (3, 'r'), (2, 'v'), (1, 'b')],
             'b': [(6, 'b'), (5, 'g'), (4, 'y'), (3, 'o'), (2, 'r'), (1, 'v')],
             'v': [(6, 'v'), (5, 'b'), (4, 'g'), (3, 'y'), (2, 'o'), (1, 'r')]}


def get_dist(curr, next):
    dist = 1
    while path[(curr+dist) % len(path)] != next:
        dist += 1
    return dist


def part1(input):
    dist, curr = 0, 0
    for c in input:
        n = get_dist(curr, c)
        dist += n
        curr = (curr+n) % len(path)
    return dist


def part2(input):
    c = Counter(input)
    curr, dist = 0, 0
    while (len(c) > 0):
        for best in distances[path[curr]]:
            if best[1] in c:
                dist += best[0]
                c.subtract(best[1])
                curr = (curr+best[0]) % len(path)
                if (c[best[1]] == 0):
                    c.pop(best[1])
                break
    return dist


def solve() -> None:
    input = stdin.readline()
    print(part1(input))
    print(part2(input))


if __name__ == '__main__':
    solve()
