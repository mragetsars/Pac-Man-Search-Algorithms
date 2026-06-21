"""Command-line tester for the Pac-Man AI search solvers."""

import argparse
import time
from copy import deepcopy
from pathlib import Path

import pandas as pd
from tabulate import tabulate

from config import MAPS_DIR, REPORTS_DIR, SOLVER_MODES, SOLVERS, TIME_LIMITS
from core.environment.game import PacmanGame
from core.environment.map_loader import MapLoader


def run_solver(solver, game, timeout=1):
    """Run a solver on a deep-copied game instance and return path plus elapsed time."""
    t1 = time.time()
    moves = solver(deepcopy(game), timeout=timeout)
    t2 = time.time()
    return moves, t2 - t1


def _classify_result(moves, elapsed_time, timeout):
    """Classify solver output while distinguishing timeout from unsolved search."""
    if moves is None:
        if elapsed_time >= max(0.0, timeout - 0.05):
            return 0, "Timeout"
        return 0, "NotFound"
    if len(moves) <= 1:
        return 0, "Timeout"
    return len(moves) - 1, "Success"


def run_test(file_path, timeout_overrides=None):
    """Run all configured solvers on one map and return a pandas DataFrame."""
    df = pd.DataFrame(columns=["Algorithm", "Time", "Numof Moves", "Result"])
    timeout_overrides = timeout_overrides or {}

    is_wall, player, ghosts, snacks = MapLoader(file_path=file_path).load()
    game = PacmanGame(player=player, ghosts=ghosts, snacks=snacks, is_wall=is_wall, move_direction="")

    for solver_mode in SOLVER_MODES:
        timeout = timeout_overrides.get(solver_mode, TIME_LIMITS[solver_mode])
        try:
            moves, elapsed_time = run_solver(
                solver=SOLVERS[solver_mode],
                game=deepcopy(game),
                timeout=timeout,
            )
            num_moves, result = _classify_result(moves, elapsed_time, timeout)
        except Exception as exc:  # keep tester robust for all solvers/maps
            elapsed_time = 0.0
            num_moves = 0
            result = f"Error: {type(exc).__name__}"

        df.loc[len(df)] = [solver_mode, elapsed_time, num_moves, result]

    df["Time"] = df["Time"].apply(lambda x: f"{x:.2f}")
    return df


def run_all_tests(map_numbers=None, timeout=None, save_dir=None):
    """Run configured maps and optionally save each result DataFrame as CSV."""
    map_numbers = map_numbers or range(1, 11)
    timeout_overrides = None
    if timeout is not None:
        timeout_overrides = {mode: timeout for mode in SOLVER_MODES}

    if save_dir is not None:
        save_dir = Path(save_dir)
        save_dir.mkdir(parents=True, exist_ok=True)

    results = {}
    for i in map_numbers:
        map_file = MAPS_DIR / f"map{i}.txt"
        result_df = run_test(file_path=str(map_file), timeout_overrides=timeout_overrides)
        results[i] = result_df

        print(f"Results on map{i}:")
        print(tabulate(result_df, headers="keys", tablefmt="fancy_grid", showindex=False))
        print()

        if save_dir is not None:
            result_df.to_csv(save_dir / f"map{i}_results.csv", index=False)

    return results


def parse_args():
    parser = argparse.ArgumentParser(description="Run Pac-Man search solvers on assignment maps.")
    parser.add_argument(
        "--maps",
        nargs="*",
        type=int,
        default=None,
        help="Map numbers to run, e.g. --maps 1 2 3. Defaults to 1 through 10.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=None,
        help="Override every solver timeout in seconds for quick smoke tests.",
    )
    parser.add_argument(
        "--save-dir",
        type=str,
        default=None,
        help="Directory for per-map CSV result files. Defaults to no file output.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    from multiprocessing import freeze_support

    freeze_support()
    args = parse_args()
    save_dir = args.save_dir
    if save_dir is None and args.maps is None and args.timeout is None:
        # Default behavior remains console-only. Use --save-dir reports/results to save DataFrames.
        save_dir = None
    run_all_tests(map_numbers=args.maps, timeout=args.timeout, save_dir=save_dir)
