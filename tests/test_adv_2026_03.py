from . import test_utils as tu

sol = tu.import_solution(__file__)

_INPUTS = tu.get_inputs(
    __file__,
    {
        "small_1_1",
        "small_a_1_2",
        "small_a_1_3",
        "small_1_5",
        "small_a_2_1",
        "small_a_2_2",
        "small_a_2_3",
        "small_a_2_4",
        "small_a_5",
        "small_a_30",
        "small_b_1_2",
        "small_b_1_3",
        "small_b_1_4",
        "small_b_6_1",
        "small_b_6_2",
        "small_b_196",
        "p",
    },
)


test_solve_a_single = _INPUTS.get_test(
    sol.solve_a,
    {
        "small_a_1_2": 1,
        "small_a_1_3": 1,
        "small_a_2_1": 2,
        "small_a_2_2": 2,
        "small_a_2_3": 2,
        "small_a_2_4": 2,
        "small_a_5": 5,
        "small_a_30": 30,
    },
)

test_solve_b_single = _INPUTS.get_test(
    sol.solve_b,
    {
        "small_b_1_2": 1,
        "small_b_1_3": 1,
        "small_b_1_4": 1,
        "small_b_6_1": 6,
        "small_b_6_2": 6,
        "small_b_196": 196,
    },
)

test_solve_a, test_solve_b = _INPUTS.get_tests(
    (sol.solve_a, sol.solve_b),
    {"small_1_1": (1, 1), "small_1_5": (1, 5), "p": (415, 2553)},
)
