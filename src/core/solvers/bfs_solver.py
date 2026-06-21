from collections import deque
from ..environment.game import PacmanGame
import time

"""
    Use this method (or any defined method by yourself) to run BFS algorithm on a given 'game'.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
"""
def bfs_solver(game: PacmanGame, timeout=10):
    start = time.time()
    q = deque()
    q.append((game, [game.get_info()]))
    visited = {game.get_state()}

    while q:
        if time.time() - start > timeout:
            return None

        g, infos = q.popleft()
        if g.is_goal():
            return infos

        for _, next in g.get_next_states():
            st = next.get_state()
            if st not in visited:
                visited.add(st)
                q.append((next, infos + [next.get_info()]))

    return None