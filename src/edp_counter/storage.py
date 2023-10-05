"""Enregistrement horodate des passages d'EDP."""
from __future__ import annotations

import csv
import datetime as dt
import os
from typing import Optional


class CountStorage:
    """Journalise chaque passage d'EDP dans un fichier CSV."""

    def __init__(self, output_dir: str = "output") -> None:
        os.makedirs(output_dir, exist_ok=True)
        self.events_path = os.path.join(output_dir, "events.csv")
        if not os.path.exists(self.events_path):
            with open(self.events_path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["timestamp", "track_id", "class_id", "direction"])

    def log_event(self, track_id: int, class_id: int, direction: int,
                  when: Optional[dt.datetime] = None) -> None:
        when = when or dt.datetime.now()
        with open(self.events_path, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([when.isoformat(timespec="seconds"),
                                    track_id, class_id, direction])

    def flush(self, when=None) -> None:
        pass
