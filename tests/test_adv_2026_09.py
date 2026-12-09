import pytest

from . import test_utils as tu

sol = tu.import_solution(__file__)


@pytest.mark.parametrize(
    ("pos", "expected"),
    [
        ((0, 0), 1),
        ((2, 25), 2026),
    ],
)
def test_position_factor(pos: tuple[int, int], expected: int) -> None:
    assert sol.position_factor(pos) == expected


_INPUTS = tu.get_inputs(__file__, {"small_1", "small_2", "small_3", "p"})

SMALL_1_PROP_A = """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""

SMALL_1_PROP_B = """F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ"""

SMALL_2_PROP_A = """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""

SMALL_2_PROP_B = """F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J"""


test_propagate_a, test_propagate_b = _INPUTS.get_tests(
    (sol.propagate_a, sol.propagate_b),
    {
        "small_1": (SMALL_1_PROP_A, SMALL_1_PROP_B),
        "small_2": (SMALL_2_PROP_A, SMALL_2_PROP_B),
    },
)

test_solve_a, test_solve_b = _INPUTS.get_tests(
    (sol.solve_a, sol.solve_b),
    {
        "small_1": (290521, 662985),
        "small_2": (1853455, 2663193),
        "small_3": (50104, 50104),
        "p": (8037864807, 8717485859),
    },
)
