#!/usr/bin/env python3

from sys import stdin


def solve() -> None:
    [seed, password_start, password_length] = stdin.read().splitlines()
    seed = seed.split("Seed: ")[1]
    password_start = int(password_start.split("Password start: ")[1])
    password_length = int(password_length.split("Password length: ")[1])
    n = 0
    while len(seed) < password_start + password_length:
        to_add = seed[n:n+n+1]
        seed += to_add[::-1]
        n += 1
    print(seed[password_start-1:password_start+password_length-1])


if __name__ == '__main__':
    solve()
