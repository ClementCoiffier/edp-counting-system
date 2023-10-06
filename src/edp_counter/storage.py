"""Enregistrement horodate des comptages (evenements + agregation)."""
from __future__ import annotations

import csv
import datetime as dt
import os
from typing import Optional


class CountStorage:
    """Journalise chaque passage d'EDP et agrege les comptages par periode.

    Deux fichiers CSV sont produits dans ``output_dir`` :
      - ``events.csv``  : un enregistrement par passage (horodatage, classe, sens),
      - ``summary.csv`` : le nombre de passages par fenetre de temps
        (``sampling_minutes``), pour produire des statistiques.
    """

    def __init__(self, output_dir: str = "output", sampling_minutes: int = 60) -> None:
        os.makedirs(output_dir, exist_ok=True)
        self.events_path = os.path.join(output_dir, "events.csv")
        self.summary_path = os.path.join(output_dir, "summary.csv")
        self.sampling = dt.timedelta(minutes=sampling_minutes)
        self._window_start: Optional[dt.datetime] = None
        self._window_count = 0
        self._init_files()

    def _init_files(self) -> None:
        if not os.path.exists(self.events_path):
            with open(self.events_path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["timestamp", "track_id", "class_id", "direction"])
        if not os.path.exists(self.summary_path):
            with open(self.summary_path, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["window_start", "window_end", "count"])

    def log_event(self, track_id: int, class_id: int, direction: int,
                  when: Optional[dt.datetime] = None) -> None:
        """Enregistre un passage d'EDP."""
        when = when or dt.datetime.now()
        with open(self.events_path, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([when.isoformat(timespec="seconds"),
                                    track_id, class_id, direction])
        self._accumulate(when)

    def _accumulate(self, when: dt.datetime) -> None:
        if self._window_start is None:
            self._window_start = when
        self._window_count += 1
        if when - self._window_start >= self.sampling:
            self.flush(when)

    def flush(self, when: Optional[dt.datetime] = None) -> None:
        """Ecrit la fenetre de comptage courante dans le resume."""
        if self._window_start is None:
            return
        when = when or dt.datetime.now()
        with open(self.summary_path, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([
                self._window_start.isoformat(timespec="seconds"),
                when.isoformat(timespec="seconds"),
                self._window_count,
            ])
        self._window_start = None
        self._window_count = 0
