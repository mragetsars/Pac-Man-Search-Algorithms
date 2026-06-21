from ..environment.game import PacmanGame
from .dfs_solver import dfs
from copy import deepcopy
import time

"""
    Use this method (or any defined method by yourself) to run IDS algorithm on a given 'game' with a given 'max_limit'.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
    It's recommended to use the earlier defined DFS function here.
"""
def ids_solver(game: PacmanGame, max_limit: int = 1000, timeout=10):
    start = time.time()
    for d in range(max_limit + 1):
        if time.time() - start > timeout:
            return None
        res = dfs(game, start, timeout, depth_limit=d)
        if res is not None:
            return res
    return None