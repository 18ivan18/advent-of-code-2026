#!/usr/bin/env python3

from sys import stdin
from collections import defaultdict
import networkx as nx


def part_1(input):
    g = nx.Graph()
    edges = []
    for line in input:
        f, t = line.split('-')
        for to in t.split(','):
            edges.append((f, to, 1))
    g.add_weighted_edges_from(edges)
    corners = [n for n, d in g.degree if d == 2]
    # print(g, corners)
    distances = []
    for corner in corners:
        distances.append(
            nx.single_source_dijkstra_path_length(g, source=corner))
    for node in g.nodes:
        if len(set({distances[0][node], distances[1][node], distances[2][node], distances[3][node]})) == 1:
            return node


def solve() -> None:
    input = stdin.read().splitlines()
    print(part_1(input))


if __name__ == '__main__':
    solve()
