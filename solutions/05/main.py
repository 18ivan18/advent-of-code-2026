#!/usr/bin/env python3

from sys import stdin
import itertools


def is_digit(token):
    return len(token) == 1 and token[0] >= '0' and token[0] <= '9'


def is_op(token, op):
    return len(token) == 2 and token[0] == op and token[1] >= '0' and token[1] <= '9'


def append(num, token, max_numbers=None):
    token = int(token)
    if num == 0:
        return token
    if max_numbers is not None and len(str(num)+str(token)) > max_numbers:
        return num
    return int(str(num)+str(token))


def to_oct(num, max_numbers=None):
    o = oct(num)[2:]
    if max_numbers is not None and len(o) > max_numbers:
        return num
    return int(o)


def is_oct(token):
    return token == 'oct'


def is_replace(token):
    return len(token) == 4 and is_digit(token[0]) and is_digit(token[-1]) and token[1] == '-' and token[2] == '>'


def repl(num, a, b):
    return int(str(num).replace(a, b))


def is_backspace(token):
    return token == 'bksp'


def backspace(num):
    if len(str(num)) == 1:
        return 0
    return int(str(num)[:-1])


def part_1(tokens):
    nums = set({0})
    for number_of_tokens in range(1, 4):
        tokens_perms = itertools.product(tokens, repeat=number_of_tokens)
        for token_perm in tokens_perms:
            num = 0

            for token in token_perm:
                if is_digit(token):
                    num = append(num, token)
                if is_op(token, '*'):
                    num *= int(token[1])
                if is_op(token, '/'):
                    num //= int(token[1])
                if is_oct(token):
                    num = to_oct(num)
                if is_replace(token):
                    num = repl(num, token[0], token[-1])
                if is_backspace(token):
                    num = backspace(num)
            if not num in nums:
                # print('adding', num, token_perm)
                nums.add(num)
    return sum(list(nums))


def part_2(tokens):
    nums = set({0})
    prev_len = None
    max_len = 4
    while prev_len != len(nums) or prev_len == None:
        prev_len = len(nums)
        for token in tokens:
            nnums = nums.copy()
            for num in nums:
                if is_digit(token):
                    num = append(num, token, max_len)
                if is_op(token, '*'):
                    nnum = num*int(token[1])
                    if len(str(nnum)) <= max_len:
                        num = nnum
                if is_op(token, '/'):
                    num //= int(token[1])
                if is_oct(token):
                    num = to_oct(num, max_len)
                if is_replace(token):
                    num = repl(num, token[0], token[-1])
                if is_backspace(token):
                    num = backspace(num)
                nnums.add(num)
            nums = nnums

    return sum(list(nums))


def solve() -> None:
    tokens = [x[1:-1] for x in stdin.read().split()]
    print(part_1(tokens))
    print(part_2(tokens))


if __name__ == '__main__':
    solve()
