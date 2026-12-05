import itertools
import typing

_START_VALUE = 0


def _press_oct(cur_val: int) -> int:
    return int(oct(cur_val)[2:])


def _press_bksp(cur_val: int) -> int:
    if cur_val < 10:
        return _START_VALUE
    return int(str(cur_val)[:-1])


def _extract_value_from_button(in_str: str) -> int:
    return int(in_str[2:-1])


def _extract_replacement(in_str: str) -> tuple[str, str]:
    assert "->" in in_str
    pattern_str, target_str = in_str[1:-1].split("->")
    return pattern_str, target_str


def _press_replace(cur_val: int, pattern: str, target: str) -> int:
    return int(str(cur_val).replace(pattern, target))


def _press_append(cur_val: int, postfix: str) -> int:
    return int(str(cur_val) + postfix)


def _parse_button(in_str: str) -> typing.Callable[[int], int]:
    if in_str == "[oct]":
        return _press_oct
    if in_str == "[bksp]":
        return _press_bksp
    if in_str[1] == "*":
        return lambda cur_val: cur_val * _extract_value_from_button(in_str)
    if in_str[1] == "/":
        return lambda cur_val: cur_val // _extract_value_from_button(in_str)
    if "->" in in_str:
        return lambda cur_val: _press_replace(cur_val, *_extract_replacement(in_str))
    return lambda cur_val: _press_append(cur_val, in_str[1:-1])


def _parse_input(in_str: str) -> list[typing.Callable[[int], int]]:
    return [_parse_button(_) for _ in in_str.split()]


def _simulate_single_press(cur_val: int, button: typing.Callable[[int], int]) -> int:
    new_val = button(cur_val)
    if len(str(new_val)) > 4:
        return cur_val
    return new_val


def _simulate_all_presses(presses: tuple[typing.Callable[[int], int], ...]) -> int:
    cur_val = _START_VALUE
    for _ in presses:
        cur_val = _simulate_single_press(cur_val, _)
    return cur_val


def _reachable_numbers(
    buttons: list[typing.Callable[[int], int]], presses: int
) -> set[int]:
    return {
        _simulate_all_presses(presses)
        for presses in itertools.product(buttons, repeat=presses)
    }


def solve_a(in_str: str) -> int:
    return sum(_reachable_numbers(_parse_input(in_str), 3))


def _add_one_press(
    buttons: list[typing.Callable[[int], int]], known_values: set[int]
) -> set[int]:
    return known_values | {
        _simulate_single_press(_, button)
        for _, button in itertools.product(known_values, buttons)
    }


def _reachable_numbers_b(buttons: list[typing.Callable[[int], int]]) -> set[int]:
    reachable = {_START_VALUE}

    new_set = _add_one_press(buttons, reachable)
    while new_set != reachable:
        reachable = new_set
        new_set = _add_one_press(buttons, reachable)
    return new_set


def solve_b(in_str: str) -> int:
    return sum(_reachable_numbers_b(_parse_input(in_str)))
