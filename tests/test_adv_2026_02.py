import pytest

from . import test_utils as tu

sol = tu.import_solution(__file__)

_INPUTS = tu.get_inputs(__file__, {"p"})


test_solve_a, test_solve_b = _INPUTS.get_tests(
    (sol.solve_a, sol.solve_b),
    {
        "p": (3958, 6511),
    },
)


@pytest.mark.parametrize(
    ("program", "expected"),
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_total_distance(program: str, expected: int) -> None:
    assert sol.total_distance(program) == expected


@pytest.mark.parametrize(
    ("program", "expected"),
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_best_distance(program: str, expected: int) -> None:
    assert sol.best_distance(program) == expected


# def test_fuck():
#     print(sol.solve_b("rybryb"))
