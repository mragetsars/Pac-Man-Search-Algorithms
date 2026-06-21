from ..environment.game import PacmanGame
from copy import deepcopy
import time

"""
    Use this method (or any defined method by yourself) to run DFS algorithm on a given 'game' with a given 'heuristic.
    At the end, you must return the walked path represented as a list of moves by using use PacmanGame.get_info()
"""
def dfs(game: PacmanGame, start_time, timeout, depth_limit=1000):
    st = [(game, [game.get_info()], 0)]
    vis = {game.get_state()}

    while st:
        if time.time() - start_time > timeout:
            return None

        g, infos, d = st.pop()
        if g.is_goal():
            return infos

        if d >= depth_limit:
            continue

        for _, next in g.get_next_states():
            s = next.get_state()
            if s not in vis:
                vis.add(s)
                st.append((next, infos + [next.get_info()], d + 1))

    return None


def dfs_solver(game: PacmanGame, timeout=10):
    start_time = time.time()
    return dfs(game, start_time, timeout, depth_limit=1000)