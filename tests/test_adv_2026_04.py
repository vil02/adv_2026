import pytest

from . import test_utils as tu

sol = tu.import_solution(__file__)


@pytest.mark.parametrize(
    ("in_str", "expected"),
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
        ("????r?o?", 3),
        ("o???b?g", 5),
        ("??oyo??v", 6),
        ("??b?g", 3),
        ("??v?gg??", 4),
        ("yrrorrrrrrrrrrrrrrrrrrrrrrrrrrrrr?", 33),
        ("rvgo", 4),
        ("?", 1),
        ("r", 1),
    ],
)
def test_minimal_number_of_instructions(in_str: str, expected: int) -> None:
    assert sol.minimal_number_of_instructions(in_str) == expected


_INPUTS = tu.get_inputs(__file__, {"small", "small_b", "p"})

test_solve_a = _INPUTS.get_test(sol.solve_a, {"small": 16, "p": 7964})
test_solve_b = _INPUTS.get_test(sol.solve_b, {"small_b": 16, "p": 1579})
