def _parse_input_a(in_str: str) -> list[str]:
    return in_str.splitlines()


def minimal_number_of_instructions(in_str: str) -> int:
    return next(
        period
        for period in range(1, len(in_str) + 1)
        if all(len(set(in_str[_::period]) - {"?"}) <= 1 for _ in range(period))
    )


def solve_a(in_str: str) -> int:
    return sum(minimal_number_of_instructions(_) for _ in _parse_input_a(in_str))


def _parse_input_b(in_str: str) -> str:
    return "".join(_parse_input_a(in_str))


def solve_b(in_str: str) -> int:
    return minimal_number_of_instructions(_parse_input_b(in_str))
