type Pos = tuple[int, int]


def _parse_input(in_str: str) -> dict[Pos, str]:
    return {
        (x, y): c
        for y, line in enumerate(in_str.splitlines())
        for x, c in enumerate(line)
    }


_N = (0, -1)
_S = (0, 1)
_W = (-1, 0)
_E = (1, 0)


REVERSE_DIR = {
    _N: _S,
    _S: _N,
    _W: _E,
    _E: _W,
}
DIRS = REVERSE_DIR.keys()

SHAPES = {
    "|": {_N, _S},
    "-": {_W, _E},
    "F": {_S, _E},
    "7": {_S, _W},
    "L": {_N, _E},
    "J": {_N, _W},
}


def _shift(pos: Pos, direction: Pos) -> Pos:
    return pos[0] + direction[0], pos[1] + direction[1]


def _get_candidates(cur_board: dict[Pos, str], pos: Pos) -> list[str]:
    required = set()
    forbidden = set()

    for direction in DIRS:
        neighbor = cur_board.get(_shift(pos, direction))

        if neighbor is None or neighbor == "#":
            forbidden.add(direction)
        elif neighbor in SHAPES:
            if REVERSE_DIR[direction] in SHAPES[neighbor]:
                required.add(direction)
            else:
                forbidden.add(direction)

    return [
        shape
        for shape, conns in SHAPES.items()
        if required.issubset(conns) and conns.isdisjoint(forbidden)
    ]


def _propagate(board: dict[Pos, str]) -> bool:
    changed = True
    while changed:
        changed = False
        for pos, cell in board.items():
            if cell == ".":
                candidates = _get_candidates(board, pos)
                if not candidates:
                    return False
                if len(candidates) == 1:
                    board[pos] = candidates[0]
                    changed = True

        if _has_premature_loop(board):
            return False

    return True


def _propagated_board(board: dict[Pos, str]) -> dict[Pos, str]:
    new_board = board.copy()
    _propagate(new_board)

    return new_board


def _limits(board: dict[Pos, str]) -> tuple[int, int]:
    return 1 + max(x for x, _ in board), 1 + max(y for _, y in board)


def _board_to_str(board: dict[Pos, str]) -> str:
    x_limit, y_limit = _limits(board)
    return "\n".join(
        "".join(board[(x, y)] for x in range(x_limit)) for y in range(y_limit)
    )


def position_factor(pos: Pos) -> int:
    return 1 + pos[1] + 1000 * pos[0]


def _print_time(board: dict[Pos, str]) -> int:
    print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    return sum(
        print_times[c] * position_factor(pos)
        for pos, c in board.items()
        if c in print_times
    )


def propagate_a(in_str: str) -> str:
    return _board_to_str(_propagated_board(_parse_input(in_str)))


def solve_a(in_str: str) -> int:
    return _print_time(_propagated_board(_parse_input(in_str)))


def _walk_component(board: dict[Pos, str], start: Pos) -> set[Pos]:
    component = set()
    to_visit = [start]

    while to_visit:
        curr = to_visit.pop()
        if curr in component:
            continue
        component.add(curr)
        for direction in SHAPES[board[curr]]:
            nxt = _shift(curr, direction)
            neighbor = board.get(nxt)
            if neighbor in SHAPES and REVERSE_DIR[direction] in SHAPES[neighbor]:
                to_visit.append(nxt)

    return component


def _has_premature_loop(board: dict[Pos, str]) -> bool:
    total_trace_cells = sum(c != "#" for c in board.values())
    visited = set()

    for pos, cell in board.items():
        if cell in SHAPES and pos not in visited:
            comp = _walk_component(board, pos)
            visited |= comp
            is_closed = all(
                _shift(p, d) in comp for p in comp for d in SHAPES[board[p]]
            )
            if is_closed and len(comp) < total_trace_cells:
                return True

    return False


def _backtrack(cur_board: dict[Pos, str]) -> dict[Pos, str] | None:
    if not _propagate(cur_board):
        return None

    # Pick the '.' cell with the fewest valid candidates (heuristic)
    unresolved = [
        (pos, _get_candidates(cur_board, pos))
        for pos, cell in cur_board.items()
        if cell == "."
    ]
    if not unresolved:
        return cur_board
    pos, candidates = min(unresolved, key=lambda item: len(item[1]))

    for shape in candidates:
        next_board = cur_board.copy()
        next_board[pos] = shape
        result = _backtrack(next_board)
        if result is not None:
            return result

    return None


def _propagated_board_loop(board: dict[Pos, str]) -> dict[Pos, str]:
    solved = _backtrack(board.copy())
    assert solved is not None
    return solved


def propagate_b(in_str: str) -> str:
    return _board_to_str(_propagated_board_loop(_parse_input(in_str)))


def solve_b(in_str: str) -> int:
    return _print_time(_propagated_board_loop(_parse_input(in_str)))
