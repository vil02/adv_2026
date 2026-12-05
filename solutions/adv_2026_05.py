import typing

_START_VALUE = 0


def _press_oct(cur_val: int) -> int:
    return int(oct(cur_val)[2:])


def _press_bksp(cur_val: int) -> int:
    return cur_val // 10


def _extract_value_from_button(button: str) -> int:
    assert button[0] in {"*", "/"}
    return int(button[1:])


def _extract_replacement(button: str) -> tuple[str, str]:
    assert "->" in button
    pattern_str, target_str = button.split("->")
    return pattern_str, target_str


def _press_replace(cur_val: int, pattern: str, target: str) -> int:
    return int(str(cur_val).replace(pattern, target))


def _press_append(cur_val: int, postfix: str) -> int:
    return 10 * cur_val + int(postfix)


def _parse_button(in_str: str) -> typing.Callable[[int], int]:
    button = in_str[1:-1]
    if button == "oct":
        return _press_oct
    if button == "bksp":
        return _press_bksp
    if button[0] == "*":
        return lambda cur_val: cur_val * _extract_value_from_button(button)
    if button[0] == "/":
        return lambda cur_val: cur_val // _extract_value_from_button(button)
    if "->" in button:
        return lambda cur_val: _press_replace(cur_val, *_extract_replacement(button))
    return lambda cur_val: _press_append(cur_val, button)


def _parse_input(in_str: str) -> list[typing.Callable[[int], int]]:
    return [_parse_button(_) for _ in in_str.split()]


def _simulate_single_press(cur_val: int, button: typing.Callable[[int], int]) -> int:
    new_val = button(cur_val)
    if new_val > 9999:
        return cur_val
    return new_val


def _image_of_single_press(
    buttons: list[typing.Callable[[int], int]], reached: set[int]
) -> set[int]:
    return {
        _simulate_single_press(cur_val, button)
        for cur_val in reached
        for button in buttons
    }


def _reachable_numbers(
    buttons: list[typing.Callable[[int], int]], presses: int
) -> set[int]:
    reached = {_START_VALUE}
    for _ in range(presses):
        reached = _image_of_single_press(buttons, reached)
    return reached


def solve_a(in_str: str) -> int:
    return sum(_reachable_numbers(_parse_input(in_str), 3))


def _add_one_press(
    buttons: list[typing.Callable[[int], int]], known_values: set[int]
) -> set[int]:
    return known_values | _image_of_single_press(buttons, known_values)


def _reachable_numbers_b(buttons: list[typing.Callable[[int], int]]) -> set[int]:
    reachable = {_START_VALUE}
    while (new_set := _add_one_press(buttons, reachable)) != reachable:
        reachable = new_set
    return reachable


def solve_b(in_str: str) -> int:
    return sum(_reachable_numbers_b(_parse_input(in_str)))
