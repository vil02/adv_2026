import re
import typing

import z3  # type: ignore


def _add_point(
    coords: dict[str, tuple[z3.ArithRef, z3.ArithRef]], name: str
) -> tuple[z3.ArithRef, z3.ArithRef]:
    if name not in coords:
        coords[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
    return coords[name]


def _proc_at(
    solver: z3.Solver,
    coords: dict[str, tuple[z3.ArithRef, z3.ArithRef]],
    match: re.Match[str],
) -> None:
    p, x, y = match.groups()
    p_x, p_y = _add_point(coords, p)
    solver.add(p_x == int(x), p_y == int(y))


def _proc_from(
    solver: z3.Solver,
    coords: dict[str, tuple[z3.ArithRef, z3.ArithRef]],
    match: re.Match[str],
) -> None:
    p1, d_x, d_y, p2 = match.groups()
    p1_x, p1_y = _add_point(coords, p1)
    p2_x, p2_y = _add_point(coords, p2)
    solver.add(p1_x == p2_x + int(d_x), p1_y == p2_y + int(d_y))


def _proc_between(
    solver: z3.Solver,
    coords: dict[str, tuple[z3.ArithRef, z3.ArithRef]],
    match: re.Match[str],
) -> None:
    p_1, p_2, p_3 = match.groups()
    p1_x, p1_y = _add_point(coords, p_1)
    p2_x, p2_y = _add_point(coords, p_2)
    p3_x, p3_y = _add_point(coords, p_3)
    solver.add(2 * p1_x == p2_x + p3_x, 2 * p1_y == p2_y + p3_y)


def _parse_input(
    in_str: str,
) -> tuple[z3.Solver, dict[str, tuple[z3.ArithRef, z3.ArithRef]]]:
    solver = z3.Solver()
    coords: dict[str, tuple[z3.ArithRef, z3.ArithRef]] = {}

    pat_at = re.compile(r"^(\w+)\s+is at\s+([+-]?\d+),([+-]?\d+)$")
    pat_from = re.compile(r"^(\w+)\s+is\s+([+-]?\d+),([+-]?\d+)\s+from\s+(\w+)$")
    pat_between = re.compile(r"^(\w+)\s+is between\s+(\w+)\s+and\s+(\w+)$")

    for line in in_str.splitlines():
        if match := pat_at.match(line):
            _proc_at(solver, coords, match)
        elif match := pat_from.match(line):
            _proc_from(solver, coords, match)
        else:
            match = pat_between.match(line)
            assert match is not None
            _proc_between(solver, coords, match)

    return solver, coords


def _get_solve(
    unknown: str,
) -> typing.Callable[[str], str]:
    def _solve(in_str: str) -> str:
        solver, coords = _parse_input(in_str)
        assert solver.check() == z3.sat
        model = solver.model()
        unknown_x, unknown_y = coords[unknown]
        return f"{model[unknown_x]},{model[unknown_y]}"

    return _solve


solve_a = _get_solve("SHOVEL")
solve_b = _get_solve("X")
