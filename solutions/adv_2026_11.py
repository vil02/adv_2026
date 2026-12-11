import math


def _parse_plus_no_cond(in_str: str) -> tuple[str, int]:
    assert "acc +" in in_str
    assert "if" not in in_str
    _, _, _, _, shift = in_str.split(" ")
    return "+", int(shift)


def _parse_minus_no_cond(in_str: str) -> tuple[str, int]:
    assert "- acc" in in_str
    assert "if" not in in_str
    _, _, shift, _, _ = in_str.split(" ")
    return "-", int(shift)


def _parse_cond(in_str: str) -> tuple[str, int]:
    acc_name, ineq_str, limit_str = in_str.split(" ")
    assert acc_name == "acc"
    assert ineq_str in {"<", ">"}
    return ineq_str, int(limit_str)


def _parse_plus(in_str: str) -> tuple[tuple[str, int], tuple[str, int] | None]:
    assert "acc +" in in_str
    if "if" in in_str:
        cmd_str, ineq_str = in_str.split(" if ")
        return _parse_plus_no_cond(cmd_str), _parse_cond(ineq_str)
    return _parse_plus_no_cond(in_str), None


def _parse_minus(in_str: str) -> tuple[tuple[str, int], tuple[str, int] | None]:
    assert "- acc" in in_str
    if "if" in in_str:
        cmd_str, ineq_str = in_str.split(" if ")
        return _parse_minus_no_cond(cmd_str), _parse_cond(ineq_str)
    return _parse_minus_no_cond(in_str), None


def _parse_line(in_str: str) -> tuple[tuple[str, int], tuple[str, int] | None]:
    if "- acc" in in_str:
        return _parse_minus(in_str)
    return _parse_plus(in_str)


def _parse_input(in_str: str) -> list[tuple[tuple[str, int], tuple[str, int] | None]]:
    return [_parse_line(_) for _ in in_str.splitlines()]


def _evaluate_cmd(in_cmd: tuple[str, int], in_acc: int) -> int:
    operation, shift = in_cmd
    if operation == "+":
        return in_acc + shift
    assert operation == "-"
    return shift - in_acc


def _evaluate_cond(in_cond: tuple[str, int] | None, in_acc: int) -> bool:
    if in_cond is None:
        return True
    operation, limit = in_cond
    if operation == "<":
        return in_acc < limit
    assert operation == ">"
    return in_acc > limit


def _evaluate_full_cmd(
    in_cmd: tuple[str, int], in_cond: tuple[str, int] | None, in_acc: int
) -> int:
    if _evaluate_cond(in_cond, in_acc):
        return _evaluate_cmd(in_cmd, in_acc)
    return in_acc


_SPECIAL_VALUE = 2026


def _evaluate(
    in_cmds: list[tuple[tuple[str, int], tuple[str, int] | None]], start_val: int
) -> int:
    acc = start_val
    for cmd, cond in in_cmds:
        acc = _evaluate_full_cmd(cmd, cond, acc)
    return acc


def solve_a(in_str: str) -> int:
    return _evaluate(_parse_input(in_str), _SPECIAL_VALUE)


def _inv_evaluate_cmd(
    in_cmd: tuple[str, int], in_interval: tuple[int, int]
) -> tuple[int, int]:
    operation, shift = in_cmd
    low, high = in_interval
    if operation == "+":
        return low - shift, high - shift
    assert operation == "-"
    return shift - high, shift - low


def _intersect(
    a: tuple[int | float, int | float], b: tuple[int | float, int | float]
) -> tuple[int, int] | None:
    low = max(a[0], b[0])
    high = min(a[1], b[1])
    if low <= high:
        return int(low), int(high)
    return None


def _merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    merged: list[tuple[int, int]] = []
    for interval in sorted(intervals):
        if merged and merged[-1][1] + 1 >= interval[0]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], interval[1]))
        else:
            merged.append(interval)
    return merged


def _inv_evaluate_full_cmd(
    in_cmd: tuple[str, int],
    in_cond: tuple[str, int] | None,
    in_interval: tuple[int, int],
) -> list[tuple[int, int]]:
    inv_cmd_interval = _inv_evaluate_cmd(in_cmd, in_interval)
    if in_cond is None:
        return [inv_cmd_interval]

    operation, limit = in_cond
    true_domain: tuple[int | float, int | float]
    false_domain: tuple[int | float, int | float]
    if operation == "<":
        true_domain = (-math.inf, limit - 1)
        false_domain = (limit, math.inf)
    else:
        assert operation == ">"
        true_domain = (limit + 1, math.inf)
        false_domain = (-math.inf, limit)

    res: list[tuple[int, int]] = []

    true_preimage = _intersect(inv_cmd_interval, true_domain)
    if true_preimage is not None:
        res.append(true_preimage)

    false_preimage = _intersect(in_interval, false_domain)
    if false_preimage is not None:
        res.append(false_preimage)

    return _merge_intervals(res)


def _inv_evaluate(
    in_cmds: list[tuple[tuple[str, int], tuple[str, int] | None]], target_val: int
) -> list[tuple[int, int]]:
    intervals = [(target_val, target_val)]
    for cmd, cond in reversed(in_cmds):
        intervals = _merge_intervals(
            [
                iv
                for interval in intervals
                for iv in _inv_evaluate_full_cmd(cmd, cond, interval)
            ]
        )

    return intervals


def _total_length(intervals: list[tuple[int, int]]) -> int:
    return sum(_h - _l + 1 for _l, _h in intervals)


def solve_b(in_str: str) -> int:
    return _total_length(_inv_evaluate(_parse_input(in_str), _SPECIAL_VALUE))
