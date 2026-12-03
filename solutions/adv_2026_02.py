import collections
import functools


def _parse_input(in_str: str) -> str:
    return in_str.strip()


_COLORS = "roygbv"
_START_POS = _COLORS[0]


@functools.lru_cache
def _next(cur_pos: str, next_waypoint: str) -> int:
    return (_COLORS.index(next_waypoint) - _COLORS.index(cur_pos) - 1) % 6 + 1


def total_distance(program: str) -> int:
    res = 0
    cur_pos = _START_POS
    for _ in program:
        d_dist = _next(cur_pos, _)
        cur_pos = _
        res += d_dist
    return res


def solve_a(in_str: str) -> int:
    return total_distance(_parse_input(in_str))


@functools.lru_cache
def _find_best(cur_pos: str, available: tuple[str, ...]) -> str:
    return max(available, key=lambda wp: _next(cur_pos, wp))


def _decr_value(counts: dict[str, int], key: str) -> None:
    counts[key] -= 1
    if counts[key] == 0:
        del counts[key]


def best_distance(program: str) -> int:
    counts = collections.Counter(program)
    res = 0
    cur_pos = _START_POS
    while counts:
        best_key = _find_best(cur_pos, tuple(counts.keys()))
        res += _next(cur_pos, best_key)
        cur_pos = best_key
        _decr_value(counts, best_key)
    return res


def solve_b(in_str: str) -> int:
    return best_distance(_parse_input(in_str))
