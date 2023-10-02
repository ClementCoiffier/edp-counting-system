"""Comptage des objets suivis qui franchissent une ligne virtuelle."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Set, Tuple

from .geometry import has_crossed

Point = Tuple[float, float]


@dataclass
class LineCounter:
    """Compte les objets franchissant le segment [start, end].

    Chaque objet suivi est identifie par un ``track_id`` stable fourni par le
    tracker. On memorise sa derniere position afin de detecter le passage d'un
    cote a l'autre de la ligne. Un meme identifiant n'est compte qu'une fois.
    """

    start: Point
    end: Point
    up: int = 0                                          # passages sens +
    down: int = 0                                        # passages sens -
    _last: Dict[int, Point] = field(default_factory=dict)
    _counted: Set[int] = field(default_factory=set)

    @property
    def total(self) -> int:
        """Nombre total d'EDP comptes, tous sens confondus."""
        return self.up + self.down

    def update(self, track_id: int, centroid: Point) -> int:
        """Met a jour le compteur avec la position courante d'un objet suivi.

        Retourne le sens du franchissement survenu a cette image
        (0 = aucun, +1 ou -1 selon le sens).
        """
        prev = self._last.get(track_id)
        self._last[track_id] = centroid
        if prev is None:
            return 0
        direction = has_crossed(self.start, self.end, prev, centroid)
        if direction != 0 and track_id not in self._counted:
            self._counted.add(track_id)
            if direction > 0:
                self.up += 1
            else:
                self.down += 1
            return direction
        return 0

    def reset(self) -> None:
        """Remet le compteur a zero."""
        self.up = 0
        self.down = 0
        self._last.clear()
        self._counted.clear()
