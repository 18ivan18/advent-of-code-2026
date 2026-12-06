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
    # nx.center(g) works lol
    corners = [n for n, d in g.degree if d == 2]
    distances = []
    for corner in corners:
        distances.append(
            nx.single_source_dijkstra_path_length(g, source=corner))
    for node in g.nodes:
        if len(set({distances[0][node], distances[1][node], distances[2][node], distances[3][node]})) == 1:
            return node


def part_2(input, target='2026'):
    g, edges, m, distances = nx.Graph(), [], {'1': (
        47, 30), '2': (29, 59), '3': (56, 35)}, []
    for line in input:
        f, t = line.split('-')
        for to in t.split(','):
            edges.append((f, to, 1))
    g.add_weighted_edges_from(edges)
    for starter in m:
        distances.append((starter, nx.shortest_path_length(
            G=g, source=starter, target=target)))
    distance_candidates = []
    for starter, distance in distances:
        distance_candidates.append(set())
        for i in range(distance):
            for dx, dy in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
                distance_candidates[-1].add((m[starter][0] +
                                            i*dx, m[starter][1] + (distance-i)*dy))
    should_be_the_solution = distance_candidates[0] & distance_candidates[1] & distance_candidates[2]
    return should_be_the_solution


def solve() -> None:
    input = stdin.read().splitlines()
    print(part_1(input))
    print(part_2(input))


if __name__ == '__main__':
    solve()
