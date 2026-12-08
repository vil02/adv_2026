import math
import typing


def _parse_input(in_str: str) -> tuple[str, int, int]:
    seed, start_str, len_str = (_.split(": ")[1] for _ in in_str.splitlines())
    return seed, int(start_str), int(len_str)


def _char_at(seed: str, pos: int) -> str:
    assert seed
    cur_pos = pos
    while cur_pos > len(seed):
        offset = cur_pos - len(seed)
        step = math.isqrt(2 * offset)
        if offset > step * (step + 1) // 2:
            step += 1
        cur_pos = step * (step + 3) // 2 - offset
    return seed[cur_pos - 1]


def _generate_pass(seed: str, pass_start: int, pass_len: int) -> str:
    return "".join(_char_at(seed, _) for _ in range(pass_start, pass_start + pass_len))


def _get_solve(start_shift: int) -> typing.Callable[[str], str]:
    def _solve(in_str: str) -> str:
        seed, pass_start, pass_len = _parse_input(in_str)
        return _generate_pass(seed, pass_start + start_shift, pass_len)

    return _solve


solve_a = _get_solve(0)
solve_b = _get_solve(100000000000000)
