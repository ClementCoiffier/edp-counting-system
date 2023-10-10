"""Affichage des detections, de la ligne de comptage et des statistiques."""
from __future__ import annotations

from typing import Iterable, Optional

import cv2

from .counter import LineCounter
from .detector import Track

# Couleurs BGR
_BOX_COLOR = (0, 200, 0)
_LINE_COLOR = (0, 0, 255)
_TEXT_COLOR = (255, 255, 255)


def draw_overlay(
    frame,
    tracks: Iterable[Track],
    counter: LineCounter,
    fps: Optional[float] = None,
):
    """Dessine sur l'image les boites, la ligne de comptage et les compteurs."""
    # Ligne de comptage
    start = (int(counter.start[0]), int(counter.start[1]))
    end = (int(counter.end[0]), int(counter.end[1]))
    cv2.line(frame, start, end, _LINE_COLOR, 2)

    # Boites englobantes et identifiants de suivi
    for t in tracks:
        x1, y1, x2, y2 = (int(v) for v in t.bbox)
        cv2.rectangle(frame, (x1, y1), (x2, y2), _BOX_COLOR, 2)
        cx, cy = (int(t.centroid[0]), int(t.centroid[1]))
        cv2.circle(frame, (cx, cy), 3, _BOX_COLOR, -1)
        cv2.putText(frame, f"#{t.track_id}", (x1, y1 - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, _BOX_COLOR, 1)

    # Bandeau de statistiques
    label = f"EDP comptes : {counter.total}  (+{counter.up} / -{counter.down})"
    cv2.rectangle(frame, (0, 0), (frame.shape[1], 30), (0, 0, 0), -1)
    cv2.putText(frame, label, (10, 21),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, _TEXT_COLOR, 2)
    if fps is not None:
        cv2.putText(frame, f"{fps:4.1f} FPS", (frame.shape[1] - 110, 21),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, _TEXT_COLOR, 2)
    return frame
