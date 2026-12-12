from . import test_utils as tu

sol = tu.import_solution(__file__)

_INPUTS = tu.get_inputs(__file__, {"small", "p"})

test_solve_a = _INPUTS.get_test(sol.solve_a, {"small": 19472200, "p": 953432930096864})
