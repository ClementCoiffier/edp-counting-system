#!/usr/bin/env python3
"""Lance le comptage d'EDP sur une video ou un flux camera.

Exemple :
    python scripts/run_count.py --source data/videos/3bikes.mp4
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from edp_counter.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
