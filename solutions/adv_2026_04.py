def _parse_input_a(in_str: str) -> list[str]:
    return in_str.splitlines()


def minimal_number_of_instructions(in_str: str) -> int:
    known = [(ind, c) for ind, c in enumerate(in_str) if c != "?"]
    for _ in range(1, len(in_str)):
        instructions: dict[int, str] = {}
        for ind, c in known:
            pos = ind % _
            if pos in instructions and instructions[pos] != c:
                break
            instructions[pos] = c
        else:
            return _
    return len(in_str)


def solve_a(in_str: str) -> int:
    return sum(minimal_number_of_instructions(_) for _ in _parse_input_a(in_str))


def _parse_input_b(in_str: str) -> str:
    return "".join(_parse_input_a(in_str))


def solve_b(in_str: str) -> int:
    return minimal_number_of_instructions(_parse_input_b(in_str))
