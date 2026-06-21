PYTHON ?= python

.PHONY: setup test smoke benchmark heuristics play notebook clean

setup:
	$(PYTHON) -m pip install -r requirements.txt

test:
	$(PYTHON) -m unittest discover -s tests

smoke:
	$(PYTHON) src/tester.py --maps 1 2 3 --timeout 5

benchmark:
	$(PYTHON) src/tester.py --save-dir reports/results

heuristics:
	$(PYTHON) src/heuristic_experiments.py --maps 1 2 3 --heuristics mst nearest --weights 1 2 5 --timeout 10 --save-path reports/results/heuristic_experiments.csv

play:
	$(PYTHON) src/main.py

notebook:
	jupyter notebook notebooks/pacman_search_report.ipynb

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type d -name .ipynb_checkpoints -prune -exec rm -rf {} +
