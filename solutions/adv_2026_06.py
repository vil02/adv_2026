from __future__ import annotations

import itertools
import math

import networkx


def _parse_input(in_str: str) -> networkx.Graph[int]:
    res: networkx.Graph[int] = networkx.Graph()
    for line in in_str.splitlines():
        this_str, others = line.split("-")
        this = int(this_str)
        for _ in others.split(","):
            res.add_edge(this, int(_))
    return res


def solve_a(in_str: str) -> int:
    res = networkx.center(_parse_input(in_str))[0]
    assert isinstance(res, int)
    return res


def _find_corners(graph: networkx.Graph[int]) -> list[int]:
    res = [node for node, degree in graph.degree if degree == 2]
    assert len(res) == 4
    return res


def _get_known(graph_size: int) -> dict[int, complex]:
    known_big = {
        1: 47 + 30j,
        2: 29 + 59j,
        3: 56 + 35j,
    }
    known_small = {
        1: 11 + 20j,
        2: 10 + 22j,
        3: 12 + 20j,
    }
    return {9: known_small, 1681: known_big}[graph_size]


def _get_target_node(graph_size: int) -> int:
    return {9: 7, 1681: 2026}[graph_size]


def _interpolate_dist(
    dist_from_cor_a: int, dist_from_cor_b: int, grid_size: int
) -> complex:
    return complex(
        (dist_from_cor_a + dist_from_cor_b - grid_size + 1) // 2,
        (dist_from_cor_a - dist_from_cor_b + grid_size - 1) // 2,
    )


def solve_b(in_str: str) -> str | None:
    graph = _parse_input(in_str)
    grid_size = math.isqrt(len(graph))
    assert grid_size**2 == len(graph)
    corners = _find_corners(graph)
    dist_from_corner = {
        _: networkx.single_source_shortest_path_length(graph, _) for _ in corners
    }
    known = _get_known(len(graph))
    for cor_a, cor_b in itertools.permutations(corners, 2):
        if dist_from_corner[cor_a][cor_b] >= grid_size:
            continue

        positions = {
            _: _interpolate_dist(
                dist_from_corner[cor_a][_], dist_from_corner[cor_b][_], grid_size
            )
            for _ in graph
        }

        offset = known[1] - positions[1]
        if all(positions[_v] + offset == _p for _v, _p in known.items()):
            res = positions[_get_target_node(len(graph))] + offset
            return f"{res.real:.0f},{res.imag:.0f}"
    return None
