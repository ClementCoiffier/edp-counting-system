"""Comptage des objets suivis qui franchissent une ligne virtuelle."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Tuple

from .geometry import has_crossed

Point = Tuple[float, float]


@dataclass
class LineCounter:
    """Compte les objets franchissant le segment [start, end] (version initiale)."""

    start: Point
    end: Point
    total: int = 0
    _last: Dict[int, Point] = field(default_factory=dict)

    def update(self, track_id: int, centroid: Point) -> int:
        prev = self._last.get(track_id)
        self._last[track_id] = centroid
        if prev is None:
            return 0
        direction = has_crossed(self.start, self.end, prev, centroid)
        if direction != 0:
            self.total += 1
        return direction
