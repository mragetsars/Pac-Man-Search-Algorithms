"""Fast regression tests for the Pac-Man search assignment."""

import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from config import MAPS_DIR  # noqa: E402
from core.environment.game import PacmanGame  # noqa: E402
from core.environment.map_loader import MapLoader  # noqa: E402
from core.solvers.astar_solver import astar_solver  # noqa: E402
from core.solvers.bfs_solver import bfs_solver  # noqa: E402
from core.solvers.weighted_astar_solver import weighted_astar_solver  # noqa: E402


def load_game(map_name: str) -> PacmanGame:
    is_wall, player, ghosts, snacks = MapLoader(file_path=str(MAPS_DIR / map_name)).load()
    return PacmanGame(player=player, ghosts=ghosts, snacks=snacks, is_wall=is_wall, move_direction="")


class SearchCoreTests(unittest.TestCase):
    def test_map_loader_reads_dynamic_entities(self):
        game = load_game("map1.txt")
        self.assertEqual(game.player, (1, 5))
        self.assertEqual(len(game.ghosts), 1)
        self.assertEqual(len(game.snacks), 3)
        self.assertFalse(game.is_goal())

    def test_bfs_solves_tiny_map_optimally(self):
        game = load_game("map2.txt")
        path = bfs_solver(game, timeout=5)
        self.assertIsNotNone(path)
        self.assertEqual(len(path) - 1, 2)

    def test_astar_matches_bfs_on_map1(self):
        game = load_game("map1.txt")
        bfs_path = bfs_solver(game, timeout=5)
        astar_path = astar_solver(game, timeout=5)
        self.assertIsNotNone(bfs_path)
        self.assertIsNotNone(astar_path)
        self.assertEqual(len(bfs_path) - 1, 12)
        self.assertEqual(len(astar_path) - 1, len(bfs_path) - 1)

    def test_weighted_astar_solves_map1(self):
        game = load_game("map1.txt")
        path = weighted_astar_solver(game, weight=2, timeout=5)
        self.assertIsNotNone(path)
        self.assertGreater(len(path), 1)
        self.assertEqual(path[-1][1][0], (1, 1))


if __name__ == "__main__":
    unittest.main()
