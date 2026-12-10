from __future__ import annotations

import copy
import heapq
import itertools
import math
import typing

import networkx

type Pos = tuple[int, int]

_CRYSTAL = "#"

_N = (0, 1)
_S = (0, -1)
_W = (-1, 0)
_E = (1, 0)


def _shift(pos: Pos, shift: Pos) -> Pos:
    return pos[0] + shift[0], pos[1] + shift[1]


def _connect_walkable(
    lines: list[str],
    limits: Pos,
    pos: Pos,
    maze: networkx.Graph[Pos],
) -> None:
    for cur_dir in [_S, _E]:
        new_x, new_y = _shift(pos, cur_dir)
        if (
            0 <= new_y < limits[1]
            and 0 <= new_x < limits[0]
            and lines[new_y][new_x] != _CRYSTAL
        ):
            maze.add_edge(pos, (new_x, new_y))


def _all_separated(maze: networkx.Graph[Pos], positions: set[Pos]) -> bool:
    return all(
        not networkx.has_path(maze, _a, _b)
        for _a, _b in itertools.combinations(positions, 2)
    )


def _parse_maze(in_str: str) -> tuple[networkx.Graph[Pos], set[Pos], set[Pos]]:
    lines = in_str.splitlines()
    maze: networkx.Graph[Pos] = networkx.Graph()
    robots: set[Pos] = set()
    shelters: set[Pos] = set()

    y_limit = len(lines)
    x_limit = len(lines[0])

    for y in range(y_limit):
        for x in range(x_limit):
            char = lines[y][x]
            if char != _CRYSTAL:
                maze.add_node((x, y))
                if char == "@":
                    robots.add((x, y))
                elif char == "S":
                    shelters.add((x, y))

                _connect_walkable(lines, (x_limit, y_limit), (x, y), maze)

    assert _all_separated(maze, robots)
    assert _all_separated(maze, shelters)
    assert len(robots) == len(shelters)
    return maze, robots, shelters


def _parse_input(in_str: str) -> list[tuple[networkx.Graph[Pos], set[Pos], set[Pos]]]:
    return [_parse_maze(_) for _ in in_str.strip().split("\n\n")]


def _find_shelters(
    maze: networkx.Graph[Pos], robots: set[Pos], shelters: set[Pos]
) -> tuple[dict[Pos, Pos], dict[Pos, int]]:
    robot_to_shelter = {}
    robot_to_dist_to_shelter = {}
    available_shelters = copy.deepcopy(shelters)
    for robot in robots:
        dists = networkx.single_source_shortest_path_length(maze, robot)
        cur_shelters = [_ for _ in available_shelters if _ in dists]
        assert len(cur_shelters) == 1
        cur_shelter = cur_shelters[0]
        available_shelters.remove(cur_shelter)
        robot_to_shelter[robot] = cur_shelter
        robot_to_dist_to_shelter[robot] = dists[cur_shelter]
    return robot_to_shelter, robot_to_dist_to_shelter


def _minimal_moves_a(
    maze: networkx.Graph[Pos], robots: set[Pos], shelters: set[Pos]
) -> int:
    _, robot_to_dist_to_shelter = _find_shelters(maze, robots, shelters)
    return sum(_ for _ in robot_to_dist_to_shelter.values())


def solve_a(in_str: str) -> int:
    return math.prod(_minimal_moves_a(*_) for _ in _parse_input(in_str))


def _compute_dist_map(
    maze: networkx.Graph[Pos], robots: set[Pos], shelters: set[Pos]
) -> list[dict[Pos, int]]:
    robot_to_shelter, _ = _find_shelters(maze, robots, shelters)
    return [
        networkx.single_source_shortest_path_length(maze, robot_to_shelter[robot])
        for robot in robots
    ]


def _new_position(walkable: typing.Any, in_pos: Pos, in_dir: Pos) -> Pos:
    new_pos = _shift(in_pos, in_dir)
    if new_pos in walkable:
        return new_pos
    return in_pos


def _move_all_robots(
    walkable: typing.Any,
    robots: tuple[Pos, ...],
    in_dir: Pos,
) -> tuple[Pos, ...]:
    return tuple(_new_position(walkable, _, in_dir) for _ in robots)


def _all_robots_in_shelters(robots: tuple[Pos, ...], shelters: set[Pos]) -> bool:
    return all(_ in shelters for _ in robots)


def _minimal_moves_b(
    maze: networkx.Graph[Pos], robots: set[Pos], shelters: set[Pos]
) -> int | None:
    # dist_map[robot_index][current_pos] = distance to its shelter
    dist_map = _compute_dist_map(maze, robots, shelters)

    def _heuristic(state: tuple[Pos, ...]) -> int:
        return max(dist_map[i][pos] for i, pos in enumerate(state))

    start_state = tuple(robots)
    queue = [(_heuristic(start_state), 0, start_state)]
    g_score = {start_state: 0}

    while queue:
        _f, g, curr_robots = heapq.heappop(queue)

        if g > g_score.get(curr_robots, math.inf):
            continue

        if _all_robots_in_shelters(curr_robots, shelters):
            return g

        for cur_dir in [_S, _N, _W, _E]:

            next_state = _move_all_robots(maze.nodes, curr_robots, cur_dir)
            next_g = g + 1

            if next_g < g_score.get(next_state, math.inf):
                g_score[next_state] = next_g
                next_f = next_g + _heuristic(next_state)
                heapq.heappush(queue, (next_f, next_g, next_state))

    return None


def _minimal_moves_b_safe(
    maze: networkx.Graph[Pos], robots: set[Pos], shelters: set[Pos]
) -> int:
    res = _minimal_moves_b(maze, robots, shelters)
    assert res is not None
    return res


def solve_b(in_str: str) -> int:
    return math.prod(_minimal_moves_b_safe(*_) for _ in _parse_input(in_str))
