import heapq

from ..environment.game import PacmanGame

"""
Heuristic functions for the Pac-Man search problem.
Each function receives a PacmanGame object and returns an integer estimate.
"""


def _remaining_snack_positions(game: PacmanGame):
    return [(s.x, s.y) for s in game.snacks if s.exists]


def _manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# MST lower bound over remaining snacks plus nearest-snack connection cost.
def heuristic_1(game: PacmanGame) -> int:
    snacks = _remaining_snack_positions(game)
    if not snacks:
        return 0

    player = game.player
    nearest = min(_manhattan(player, snack) for snack in snacks)

    visited = {snacks[0]}
    cost = 0
    edges = []
    for snack in snacks[1:]:
        heapq.heappush(edges, (_manhattan(snacks[0], snack), snack))

    while edges and len(visited) < len(snacks):
        distance, node = heapq.heappop(edges)
        if node in visited:
            continue
        visited.add(node)
        cost += distance
        for snack in snacks:
            if snack not in visited:
                heapq.heappush(edges, (_manhattan(node, snack), snack))

    return nearest + cost


# Distance to the closest remaining snack.
def heuristic_2(game: PacmanGame) -> int:
    snacks = _remaining_snack_positions(game)
    if not snacks:
        return 0
    return min(_manhattan(game.player, snack) for snack in snacks)


# Distance to the farthest remaining snack.
def heuristic_3(game: PacmanGame) -> int:
    snacks = _remaining_snack_positions(game)
    if not snacks:
        return 0
    return max(_manhattan(game.player, snack) for snack in snacks)


# Sum of Pac-Man distances to all remaining snacks. Useful for comparison, but not admissible.
def heuristic_4(game: PacmanGame) -> int:
    return sum(_manhattan(game.player, (s.x, s.y)) for s in game.snacks if s.exists)


# Safety-oriented ghost proximity penalty. Useful for greedy variants, but not admissible.
def heuristic_5(game: PacmanGame) -> int:
    x, y = game.player
    return sum(max(0, 5 - (abs(x - g.x) + abs(y - g.y))) for g in game.ghosts)
