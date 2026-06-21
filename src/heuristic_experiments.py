"""Benchmark A* heuristic and weight variants for the Pac-Man search assignment."""

import argparse
import time
from copy import deepcopy
from pathlib import Path

import pandas as pd
from tabulate import tabulate

from config import MAPS_DIR
from core.environment.game import PacmanGame
from core.environment.map_loader import MapLoader
from core.solvers.heuristics import heuristic_1, heuristic_2, heuristic_3
from core.solvers.weighted_astar_solver import weighted_astar_solver

HEURISTICS = {
    "mst": heuristic_1,
    "nearest": heuristic_2,
    "farthest": heuristic_3,
}


def load_game(map_number: int) -> PacmanGame:
    is_wall, player, ghosts, snacks = MapLoader(file_path=str(MAPS_DIR / f"map{map_number}.txt")).load()
    return PacmanGame(player=player, ghosts=ghosts, snacks=snacks, is_wall=is_wall, move_direction="")


def run_variant(game: PacmanGame, heuristic_name: str, weight: float, timeout: float):
    heuristic = HEURISTICS[heuristic_name]
    start = time.time()
    path = weighted_astar_solver(deepcopy(game), heuristic_func=heuristic, weight=weight, timeout=timeout)
    elapsed = time.time() - start
    if path is None:
        result = "Timeout" if elapsed >= max(0.0, timeout - 0.05) else "NotFound"
        moves = 0
    else:
        result = "Success"
        moves = max(0, len(path) - 1)
    return elapsed, moves, result


def run_experiments(map_numbers, heuristics, weights, timeout, save_path=None):
    rows = []
    for map_number in map_numbers:
        game = load_game(map_number)
        for heuristic_name in heuristics:
            for weight in weights:
                elapsed, moves, result = run_variant(game, heuristic_name, weight, timeout)
                rows.append(
                    {
                        "Map": f"map{map_number}",
                        "Heuristic": heuristic_name,
                        "Weight": weight,
                        "Time": f"{elapsed:.2f}",
                        "Numof Moves": moves,
                        "Result": result,
                    }
                )
    df = pd.DataFrame(rows)
    print(tabulate(df, headers="keys", tablefmt="fancy_grid", showindex=False))
    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(save_path, index=False)
    return df


def parse_args():
    parser = argparse.ArgumentParser(description="Compare A* and Weighted A* heuristic variants.")
    parser.add_argument("--maps", nargs="*", type=int, default=[1, 2, 3], help="Map numbers to run.")
    parser.add_argument(
        "--heuristics",
        nargs="*",
        choices=sorted(HEURISTICS),
        default=["mst", "nearest"],
        help="Heuristics to compare.",
    )
    parser.add_argument("--weights", nargs="*", type=float, default=[1.0, 2.0, 5.0], help="A* weights to compare.")
    parser.add_argument("--timeout", type=float, default=10.0, help="Timeout per variant in seconds.")
    parser.add_argument("--save-path", type=str, default=None, help="Optional CSV output path.")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run_experiments(args.maps, args.heuristics, args.weights, args.timeout, args.save_path)
