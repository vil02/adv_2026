import itertools

Pos = tuple[int, int]


def _parse_input(in_str: str) -> set[Pos]:
    trees = set()
    for cur_y, line in enumerate(in_str.splitlines()):
        for cur_x, cur in enumerate(line):
            if cur == "#":
                trees.add((cur_x, cur_y))
    return trees


def _shift(pos: Pos, shift: Pos) -> Pos:
    return pos[0] + shift[0], pos[1] + shift[1]


def _are_corners_trees(trees: set[Pos], corners: tuple[Pos, Pos, Pos, Pos]) -> bool:
    return all(_ in trees for _ in corners)


def _get_all_corners(corner: Pos, side: Pos) -> tuple[Pos, Pos, Pos, Pos]:
    res = tuple(
        sorted(
            [
                corner,
                _shift(corner, (side[0], side[1])),
                _shift(corner, (-side[1], side[0])),
                _shift(corner, (side[0] - side[1], side[1] + side[0])),
            ]
        )
    )
    assert len(res) == 4
    return res


def _compute_side(pos_a: Pos, pos_b: Pos) -> Pos:
    return pos_b[0] - pos_a[0], pos_b[1] - pos_a[1]


def _count_squares_a(trees: set[Pos]) -> int:
    return len(
        {
            corners
            for pos_a, pos_b in itertools.combinations(trees, 2)
            if (side := _compute_side(pos_a, pos_b))[0] == 0 or side[1] == 0
            if _are_corners_trees(trees, corners := _get_all_corners(pos_a, side))
        }
    )


def solve_a(in_str: str) -> int:
    return _count_squares_a(_parse_input(in_str))


def _count_squares_b(trees: set[Pos]) -> int:
    return len(
        {
            corners
            for pos_a, pos_b in itertools.combinations(trees, 2)
            if _are_corners_trees(
                trees, corners := _get_all_corners(pos_a, _compute_side(pos_a, pos_b))
            )
        }
    )


def solve_b(in_str: str) -> int:
    return _count_squares_b(_parse_input(in_str))
