# Pac-Man Search Algorithms

> Artificial Intelligence – University of Tehran – Department of Computer Engineering

![Language](https://img.shields.io/badge/Language-Python-blue) ![Notebook](https://img.shields.io/badge/Notebook-Jupyter-yellow) ![Framework](https://img.shields.io/badge/Framework-Pygame%20%7C%20pandas-orange) ![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Overview

This repository contains **Pac-Man Search Algorithms**, a Python and Jupyter Notebook implementation of informed and uninformed graph-search methods for a dynamic Pac-Man path-planning problem. This project was developed as the *First Assignment* for the *Artificial Intelligence* course at the University of Tehran.

The project follows a complete experimental pipeline, including map loading, state-space modeling, legal action generation, ghost movement simulation, uninformed search, informed search, heuristic design, command-line evaluation, graphical visualization, and final analysis.

Pac-Man must collect all `A` fruits before collecting any `B` fruit while avoiding horizontally and vertically moving ghosts. The implementation exposes the solvers through both a text-based tester and a Pygame visualizer.

## Project Objectives

- ✅ Model the Pac-Man environment as a graph-search problem with dynamic state representation.
- ✅ Implement **BFS**, **DFS**, and **IDS** as uninformed search algorithms.
- ✅ Implement **A\*** and **Weighted A\*** as informed search algorithms.
- ✅ Define and compare multiple heuristic functions for path planning.
- ✅ Validate solver behavior on the provided assignment maps.
- ✅ Provide a graphical Pygame interface for visualizing computed paths.

## Methodology

### 1️⃣ Map Loading and Game State

Maps are stored as plain-text files under `maps/`. The `MapLoader` class parses walls, Pac-Man, ghosts, and fruit objects, then constructs a `PacmanGame` instance for search.

The search state excludes static walls and stores only the dynamic components: Pac-Man position, remaining snacks, ghost positions, ghost movement axes, and ghost directions.

### 2️⃣ Transition Generation

The **action space** consists of four unit moves: `U`, `D`, `L`, and `R`. A transition is accepted only if it stays inside the grid, avoids walls, respects the `A`-before-`B` fruit ordering rule, and avoids ghost collisions after the ghost movement step.

### 3️⃣ Uninformed Search

The project implements **BFS**, **DFS**, and **IDS** in `src/core/solvers/`. BFS is used as the optimal baseline for unit-cost maps, DFS provides a memory-light but non-optimal strategy, and IDS combines depth-limited DFS with increasing depth bounds.

### 4️⃣ Informed Search and Heuristics

The informed-search implementation uses **A\*** and **Weighted A\***. Heuristics include nearest-snack distance, farthest-snack distance, MST-based lower bound, sum-distance comparison, and ghost-proximity penalty.

The MST and nearest-snack heuristics are exposed through `src/heuristic_experiments.py` for reproducible comparison across different weights.

### 5️⃣ Evaluation and Analysis

`src/tester.py` runs the configured solvers on selected maps and prints a timing and result table. It can also save per-map result DataFrames as CSV files for assignment reporting.

## Repository Structure

The project is organized as follows:

```text
Pacman-Search-Algorithms/
├── assets/               # Pygame images and audio resources
├── docs/                 # Original assignment specification
├── maps/                 # Pac-Man map test cases
├── notebooks/            # Standardized Jupyter report notebook
├── reports/              # Generated heuristic comparison results
├── src/                  # Python source code, solvers, environment, and visualizer
├── tests/                # Fast regression tests for search behavior
├── .gitignore            # Git ignore rules
├── Makefile              # Common setup, test, benchmark, and run commands
├── README.md             # Project documentation
└── requirements.txt      # Python dependencies
```

## Setup & Usage

Create a virtual environment and install the required dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the fast regression tests:

```bash
make test
```

Run a short solver smoke test on the first three maps:

```bash
make smoke
```

Run heuristic and weight comparisons:

```bash
make heuristics
```

Launch the Jupyter report notebook:

```bash
make notebook
```

Launch the graphical Pygame visualizer:

```bash
make play
```

## Results

The fast regression tests verify that the map parser and core solvers work on small assignment maps. In the checked smoke run, BFS and A\* both solved `map1` in 12 moves and `map2` in 2 moves.

Full timing results depend on the machine and selected timeout values. Larger maps can require substantially more time, especially for DFS and IDS.

## Notes

- The Pygame visualizer requires a graphical desktop environment.
- The command-line tester and unit tests can run in headless environments.
- The original assignment PDF is retained in `docs/`.
- Large duplicate submission artifacts are excluded from the cleaned repository.

## Author

* **[Meraj Rastegar](https://github.com/mragetsars)**
