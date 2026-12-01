import collections
import typing


def _parse_input(in_str: str) -> list[int]:
    return [int(_) for _ in in_str.splitlines()]


def _sort_ids_a(counts: dict[int, int]) -> list[int]:
    return [_k for _k, _v in sorted(counts.items(), key=lambda it: it[1], reverse=True)]


def _sort_ids_b(counts: dict[int, int]) -> list[int]:
    return [_k for _k, _v in sorted(counts.items(), key=lambda it: it[1])]


def _reduce_to_result(ids: list[int]) -> int:
    return ids[0] * ids[1] * ids[2]


def _get_solve(
    sort_ids: typing.Callable[[dict[int, int]], list[int]],
) -> typing.Callable[[str], int]:
    def _solve(in_str: str) -> int:
        return _reduce_to_result(sort_ids(collections.Counter(_parse_input(in_str))))

    return _solve


solve_a = _get_solve(_sort_ids_a)
solve_b = _get_solve(_sort_ids_b)
