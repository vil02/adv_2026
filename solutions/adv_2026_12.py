from __future__ import annotations

import itertools

import networkx

Pos = tuple[int, int]
PortNode = tuple[int, int, str]
SidePair = tuple[str, str]

_WALL = "#"
_SIDES = ("U", "R", "D", "L")
_OPPOSITE: dict[str, str] = {"U": "D", "D": "U", "L": "R", "R": "L"}
_DIRS: dict[str, Pos] = {
    "U": (0, -1),
    "R": (1, 0),
    "D": (0, 1),
    "L": (-1, 0),
}


def _shift(pos: Pos, shift: Pos) -> Pos:
    return pos[0] + shift[0], pos[1] + shift[1]


def _sort_pair(a: str, b: str) -> SidePair:
    return (a, b) if a <= b else (b, a)


def _is_entrance(pos: Pos, limits: Pos) -> bool:
    x, y = pos
    x_limit, y_limit = limits
    if x not in (0, x_limit - 1) and y not in (0, y_limit - 1):
        return False

    assert (x in (0, x_limit - 1) and y == y_limit // 2) or (
        y in (0, y_limit - 1) and x == x_limit // 2
    )
    return True


def _connect_walkable(
    lines: list[str],
    limits: Pos,
    pos: Pos,
    maze: networkx.Graph[Pos],
) -> None:
    for cur_dir in (_DIRS["D"], _DIRS["R"]):
        new_x, new_y = _shift(pos, cur_dir)
        if (
            0 <= new_y < limits[1]
            and 0 <= new_x < limits[0]
            and lines[new_y][new_x] != _WALL
        ):
            maze.add_edge(pos, (new_x, new_y))


def _parse_maze(in_str: str) -> tuple[networkx.Graph[Pos], dict[str, Pos]]:
    lines = in_str.strip().splitlines()
    maze: networkx.Graph[Pos] = networkx.Graph()
    entrances: list[Pos] = []

    y_limit = len(lines)
    x_limit = len(lines[0])
    assert x_limit == y_limit
    assert x_limit % 2 == 1

    for y in range(y_limit):
        for x in range(x_limit):
            if lines[y][x] != _WALL:
                pos = (x, y)
                maze.add_node(pos)
                _connect_walkable(lines, (x_limit, y_limit), pos, maze)
                if _is_entrance(pos, (x_limit, y_limit)):
                    entrances.append(pos)

    assert len(entrances) == 4
    return maze, {
        "U": entrances[0],
        "L": entrances[1],
        "R": entrances[2],
        "D": entrances[3],
    }


def _get_entrance_distances(
    maze: networkx.Graph[Pos],
    entrances: dict[str, Pos],
) -> dict[SidePair, int]:
    distances: dict[SidePair, int] = {}
    for (side_a, pos_a), (side_b, pos_b) in itertools.combinations(
        entrances.items(), 2
    ):
        if networkx.has_path(maze, pos_a, pos_b):
            dist = networkx.shortest_path_length(maze, pos_a, pos_b)
            assert isinstance(dist, int)
            distances[_sort_pair(side_a, side_b)] = dist
    return distances


def _parse_room_id(in_str: str) -> str:
    prefix = 'Room "'
    suffix = '":'
    assert in_str.startswith(prefix)
    assert in_str.endswith(suffix)
    return in_str.removeprefix(prefix).removesuffix(suffix)


def _parse_layout(in_str: str) -> list[str]:
    return in_str.splitlines()


def _parse_single_room(
    in_str: str,
) -> tuple[str, list[str], networkx.Graph[Pos], dict[str, Pos]]:
    room_name, layout_str, maze_str = in_str.split("\n\n")
    room_id = _parse_room_id(room_name)
    layout = _parse_layout(layout_str)
    maze, entrances = _parse_maze(maze_str)
    return room_id, layout, maze, entrances


def _parse_input(
    in_str: str,
) -> dict[str, tuple[list[str], networkx.Graph[Pos], dict[str, Pos]]]:
    rooms: dict[str, tuple[list[str], networkx.Graph[Pos], dict[str, Pos]]] = {}
    for _ in in_str.split("\n\n\n"):
        room_id, layout, maze, entrances = _parse_single_room(_)
        rooms[room_id] = (layout, maze, entrances)

    return rooms


def _build_subblock_graph(
    layout: list[str],
    door_dists: dict[str, dict[SidePair, int]],
) -> networkx.Graph[PortNode]:
    size = len(layout)
    graph: networkx.Graph[PortNode] = networkx.Graph()

    for y, x in itertools.product(range(size), repeat=2):
        room_type = layout[y][x]
        dists = door_dists[room_type]

        for side_a, side_b in itertools.combinations(_SIDES, 2):
            pair = _sort_pair(side_a, side_b)
            if pair in dists:
                graph.add_edge((x, y, side_a), (x, y, side_b), weight=dists[pair])

        for side in ("R", "D"):
            nx_pos, ny_pos = _shift((x, y), _DIRS[side])
            if 0 <= nx_pos < size and 0 <= ny_pos < size:
                graph.add_edge(
                    (x, y, side), (nx_pos, ny_pos, _OPPOSITE[side]), weight=1
                )

    return graph


_START = (-1, -1, "START")
_END = (-1, -1, "END")


def _initial_dists(
    rooms: dict[str, tuple[list[str], networkx.Graph[Pos], dict[str, Pos]]],
    size: int,
) -> tuple[
    dict[str, dict[SidePair, int]],
    dict[str, dict[str, int | float]],
    dict[str, dict[str, int | float]],
]:
    """base mundane room door-to-door distances & boundary distances"""
    door_dists: dict[str, dict[SidePair, int]] = {}
    start_dists: dict[str, dict[str, int | float]] = {}
    end_dists: dict[str, dict[str, int | float]] = {}

    for room_id, (_, maze, entrances) in rooms.items():
        door_dists[room_id] = _get_entrance_distances(maze, entrances)

        left_nodes = [n for n in maze.nodes if n[0] == 0]
        right_nodes = [n for n in maze.nodes if n[0] == size - 1]
        left_lengths = networkx.multi_source_dijkstra_path_length(maze, left_nodes)
        right_lengths = networkx.multi_source_dijkstra_path_length(maze, right_nodes)

        start_dists[room_id] = {
            side: left_lengths[pos]
            for side, pos in entrances.items()
            if pos in left_lengths
        }
        end_dists[room_id] = {
            side: right_lengths[pos]
            for side, pos in entrances.items()
            if pos in right_lengths
        }
    return door_dists, start_dists, end_dists


def _compute_cur_doors(
    graph: networkx.Graph[PortNode], outer_ports: dict[str, PortNode]
) -> dict[SidePair, int]:
    """Outer door-to-door shortest distances"""
    cur_doors: dict[SidePair, int] = {}
    for side_a, side_b in itertools.combinations(_SIDES, 2):
        port_a, port_b = outer_ports[side_a], outer_ports[side_b]
        if (
            port_a in graph
            and port_b in graph
            and networkx.has_path(graph, port_a, port_b)
        ):
            cur_dist = networkx.shortest_path_length(
                graph, port_a, port_b, weight="weight"
            )
            assert isinstance(cur_dist, int)
            cur_doors[_sort_pair(side_a, side_b)] = cur_dist
    return cur_doors


def _compute_cur_ports(
    graph: networkx.Graph[PortNode],
    outer_ports: dict[str, PortNode],
    first_node: PortNode,
) -> dict[str, int | float]:
    res: dict[str, int | float] = {}
    if first_node in graph:
        from_start = networkx.single_source_dijkstra_path_length(
            graph, first_node, weight="weight"
        )
        for side, port in outer_ports.items():
            if port in from_start:
                _from_start = from_start[port]
                assert isinstance(_from_start, int)
                res[side] = _from_start
    return res


def _compute_cur_starts(
    graph: networkx.Graph[PortNode], outer_ports: dict[str, PortNode]
) -> dict[str, int | float]:
    """Shortest distances from left edge (_START) to each outer door"""
    return _compute_cur_ports(graph, outer_ports, _START)


def _compute_cur_ends(
    graph: networkx.Graph[PortNode], outer_ports: dict[str, PortNode]
) -> dict[str, int | float]:
    """Shortest distances from each outer door to right edge (_END)"""
    return _compute_cur_ports(graph, outer_ports, _END)


def _build_graph(
    size: int,
    layout: list[str],
    door_dists: dict[str, dict[SidePair, int]],
    start_dists: dict[str, dict[str, int | float]],
    end_dists: dict[str, dict[str, int | float]],
) -> networkx.Graph[PortNode]:
    graph = _build_subblock_graph(layout, door_dists)

    for y in range(size):
        left_type = layout[y][0]
        for side, dist in start_dists[left_type].items():
            graph.add_edge(_START, (0, y, side), weight=dist)

        right_type = layout[y][size - 1]
        for side, dist in end_dists[right_type].items():
            graph.add_edge((size - 1, y, side), _END, weight=dist)
    return graph


# pylint: disable=too-many-arguments,too-many-positional-arguments
def _expand_single(
    rooms: dict[str, tuple[list[str], networkx.Graph[Pos], dict[str, Pos]]],
    size: int,
    outer_ports: dict[str, PortNode],
    door_dists: dict[str, dict[SidePair, int]],
    start_dists: dict[str, dict[str, int | float]],
    end_dists: dict[str, dict[str, int | float]],
) -> tuple[
    dict[str, dict[SidePair, int]],
    dict[str, dict[str, int | float]],
    dict[str, dict[str, int | float]],
]:
    next_door_dists: dict[str, dict[SidePair, int]] = {}
    next_start_dists: dict[str, dict[str, int | float]] = {}
    next_end_dists: dict[str, dict[str, int | float]] = {}

    for room_id, (layout, _, _) in rooms.items():
        graph = _build_graph(size, layout, door_dists, start_dists, end_dists)

        next_door_dists[room_id] = _compute_cur_doors(graph, outer_ports)
        next_start_dists[room_id] = _compute_cur_starts(graph, outer_ports)
        next_end_dists[room_id] = _compute_cur_ends(graph, outer_ports)
    return next_door_dists, next_start_dists, next_end_dists


def _outer_ports(size: int) -> dict[str, PortNode]:
    mid = size // 2
    return {
        "U": (mid, 0, "U"),
        "R": (size - 1, mid, "R"),
        "D": (mid, size - 1, "D"),
        "L": (0, mid, "L"),
    }


def _expand(
    rooms: dict[str, tuple[list[str], networkx.Graph[Pos], dict[str, Pos]]],
    expansions: int,
) -> tuple[
    int,
    dict[str, dict[SidePair, int]],
    dict[str, dict[str, int | float]],
    dict[str, dict[str, int | float]],
]:
    size = len(next(iter(rooms.values()))[0])

    outer_ports = _outer_ports(size)

    door_dists, start_dists, end_dists = _initial_dists(rooms, size)
    for _ in range(expansions):
        door_dists, start_dists, end_dists = _expand_single(
            rooms, size, outer_ports, door_dists, start_dists, end_dists
        )
    return size, door_dists, start_dists, end_dists


def _shortest_path_length_from_left_to_right(
    rooms: dict[str, tuple[list[str], networkx.Graph[Pos], dict[str, Pos]]],
    expansions: int = 8,
) -> int:
    size, door_dists, start_dists, end_dists = _expand(rooms, expansions)

    target_layout = rooms["T"][0]
    final_graph = _build_subblock_graph(target_layout, door_dists)
    for y in range(size):
        for side, dist in start_dists[target_layout[y][0]].items():
            final_graph.add_edge(_START, (0, y, side), weight=dist)
        for side, dist in end_dists[target_layout[y][size - 1]].items():
            final_graph.add_edge((size - 1, y, side), _END, weight=dist)

    res = networkx.shortest_path_length(final_graph, _START, _END, weight="weight")
    assert isinstance(res, int)
    return res


def solve_a(in_str: str) -> int:
    return _shortest_path_length_from_left_to_right(_parse_input(in_str))
