#!/usr/bin/env python3

import sys
from operator import mul
from functools import reduce
import heapq

target, start = 'S', '@'


def part_1(regions):
    return reduce(mul, [find_shelters(region) for region in regions])


def part_2(regions):
    return reduce(mul, [minimum_number_of_broadcast_steps(region) for region in regions])


def dijkstra(map, start):
    distances = {}
    distances[start] = 0

    paths = {
        (i, j): None for j in range(len(map)) for i in range(len(map[j]))
    }
    queue = [(0, start)]

    while queue:
        curr_distance, curr = heapq.heappop(queue)

        if curr_distance > distances.get(curr, 999999):
            continue

        x, y = curr

        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nx, ny = (dx + x, dy + y)
            neighbour = (nx, ny)

            if not (
                nx >= 0
                and nx < len(map)
                and nx >= 0
                and ny < len(map[nx])
                and map[nx][ny] != "#"
            ):
                continue

            distance = curr_distance + 1

            if distance < distances.get(neighbour, 999999):
                distances[neighbour] = distance
                paths[neighbour] = curr
                heapq.heappush(queue, (distance, neighbour))

    return (distances, paths)


def minimum_number_of_broadcast_steps(region):
    region = region.splitlines()
    starting, shelters = [], []
    for i, x in enumerate(region):
        for j, y in enumerate(x):
            if y == start:
                starting.append((i, j))
            if y == target:
                shelters.append((i, j))
    precomputed_distances = []
    for shelter in shelters:
        precomputed_distances.append(dijkstra(region, shelter)[0])
    starting = tuple(starting)
    shelters = tuple(shelters)

    def heuristic(curr):
        return max(precomputed_distances[i][robot] for i, robot in enumerate(curr))
    q = []
    # f, state, g
    # f = g + h
    heapq.heappush(q, (heuristic(starting), starting, 0))
    seen = set()
    while len(q) > 0:
        f, current, g = heapq.heappop(q)
        if current == shelters:
            return g
        if current in seen:
            continue
        seen.add(current)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            new_robot_positions = tuple((
                (nx, ny)
                if (
                    (nx := dx + x) >= 0
                    and nx < len(region)
                    and (ny := dy + y) >= 0
                    and ny < len(region[nx])
                    and region[nx][ny] != "#"
                )
                else (x, y)
            )
                for (x, y) in current)
            if new_robot_positions not in seen:
                f = g + 1 + heuristic(new_robot_positions)
                heapq.heappush(q, (f, new_robot_positions, g + 1))


def find_shelters(region):
    region = region.splitlines()
    score = 0
    for i, x in enumerate(region):
        for j, y in enumerate(x):
            if y == start:
                score += find_shelter_distance(region, (i, j))
    return score


def find_shelter_distance(region, start):
    q = [(start, 0)]
    visited = set()
    while len(q) > 0:
        (curr_x, curr_y), dist = q.pop(0)
        if region[curr_x][curr_y] == target:
            return dist
        for neighbour in [(curr_x+dx, curr_y+dy) for dx, dy in [(1, 0), (-1, 0), (0, -1), (0, 1)]]:
            x, y = neighbour
            if x < 0 or x >= len(region) or y < 0 or y >= len(region[0]) or region[x][y] == '#':
                continue
            if neighbour not in visited:
                visited.add(neighbour)
                q.append((neighbour, dist+1))


def solve():
    regions = sys.stdin.read().split('\n\n')
    print(part_1(regions))
    print(part_2(regions))


if __name__ == "__main__":
    solve()
