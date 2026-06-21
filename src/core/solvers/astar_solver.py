from ..environment.game import PacmanGame
from .heuristics import heuristic_2
from .weighted_astar_solver import weighted_astar_solver

"""
Run A* search on a given game.
The returned path is represented as a list of PacmanGame.get_info() snapshots.
"""


def astar_solver(game: PacmanGame, timeout=100):
    return weighted_astar_solver(game, heuristic_func=heuristic_2, weight=1, timeout=timeout)
