"""Mesure lissee du nombre d'images traitees par seconde (FPS)."""
from __future__ import annotations

import time


class FpsMeter:
    """Estime le FPS instantane a l'aide d'un lissage exponentiel."""

    def __init__(self, smoothing: float = 0.9) -> None:
        self._last = time.time()
        self._fps = 0.0
        self._smoothing = smoothing

    def tick(self) -> float:
        """A appeler une fois par image ; retourne le FPS lisse courant."""
        now = time.time()
        dt = now - self._last
        self._last = now
        if dt > 0:
            self._fps = self._smoothing * self._fps + (1 - self._smoothing) * (1.0 / dt)
        return self._fps
