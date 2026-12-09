#!/usr/bin/env python3

from sys import stdin
from functools import cache

additional = 100_000_000_000_000


@cache
def find_N(num):
    n = 0
    while (n*(n-1)/2) < num:
        n += 1
    return n-1, n*(n-1)//2


def find_n(index, seed):
    l = len(seed)
    if index-1 < l:
        return seed[index-1]
    n, t_n = find_N(index - l)
    # print(f"{n=}, {t_n=}, {l=}")
    return find_n(n+t_n+l-index, seed)


def find_password(seed, password_start, password_length):
    # print(find_n(15, 'abc'))
    return ''.join([find_n(index, seed) for index in range(password_start, password_start+password_length)])


def solve() -> None:
    [seed, password_start, password_length] = stdin.read().splitlines()
    seed = seed.split("Seed: ")[1]
    password_start = int(password_start.split("Password start: ")[1])
    password_length = int(password_length.split("Password length: ")[1])
    print(find_password(seed, password_start, password_length))
    print(find_password(seed, password_start+additional, password_length))


if __name__ == '__main__':
    solve()
