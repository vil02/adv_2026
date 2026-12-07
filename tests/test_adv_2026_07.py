from . import test_utils as tu

sol = tu.import_solution(__file__)

_INPUTS = tu.get_inputs(__file__, {"small", "p"})

test_solve_a = _INPUTS.get_test(
    sol.solve_a, {"small": "10185,13797", "p": "14500,16325"}
)
test_solve_b = _INPUTS.get_test(sol.solve_b, {"p": "19344,15159"})
