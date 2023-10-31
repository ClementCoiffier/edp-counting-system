# Raccourcis de developpement
.PHONY: install test run lint

install:
	pip install -r requirements.txt

test:
	PYTHONPATH=src pytest -q

run:
	python scripts/run_count.py --source 0

# Comptage sur une video passee en argument : make video SRC=chemin.mp4
video:
	python scripts/run_count.py --source $(SRC)
