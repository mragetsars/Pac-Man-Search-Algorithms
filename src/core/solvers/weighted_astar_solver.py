import heapq
import itertools
import time

from ..environment.game import PacmanGame
from .heuristics import heuristic_2

"""
Run Weighted A* search on a given game.
The returned path is represented as a list of PacmanGame.get_info() snapshots.
"""


def weighted_astar_solver(game: PacmanGame, heuristic_func=heuristic_2, weight: float = 10, timeout=100):
    start = time.time()
    priority_queue = []
    counter = itertools.count()

    h0 = heuristic_func(game)
    heapq.heappush(priority_queue, (h0 * weight, 0, next(counter), game, [game.get_info()]))

    visited_cost = {}

    while priority_queue:
        if time.time() - start > timeout:
            return None

        _, g_cost, _, current_game, info_history = heapq.heappop(priority_queue)
        if current_game.is_goal():
            return info_history

        state = current_game.get_state()
        if state in visited_cost and visited_cost[state] <= g_cost:
            continue
        visited_cost[state] = g_cost

        for _, next_game in current_game.get_next_states():
            next_g = g_cost + 1
            h_cost = heuristic_func(next_game)
            f_cost = next_g + weight * h_cost
            heapq.heappush(
                priority_queue,
                (f_cost, next_g, next(counter), next_game, info_history + [next_game.get_info()]),
            )

    return None
