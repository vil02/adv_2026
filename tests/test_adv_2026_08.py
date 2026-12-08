from . import test_utils as tu

sol = tu.import_solution(__file__)

_INPUTS = tu.get_inputs(__file__, {"small", "p"})


test_solve_a, test_solve_b = _INPUTS.get_tests(
    (sol.solve_a, sol.solve_b),
    {"small": ("dceacbed", "edebcaac"), "p": ("krbknbpwkngqpwkr", "bgqkwkrbgqpwnkrb")},
)
