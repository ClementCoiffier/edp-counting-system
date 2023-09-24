"""Affichage des detections et de la ligne de comptage."""
from __future__ import annotations

from typing import Iterable

import cv2

from .counter import LineCounter
from .detector import Track


def draw_overlay(frame, tracks: Iterable[Track], counter: LineCounter):
    start = (int(counter.start[0]), int(counter.start[1]))
    end = (int(counter.end[0]), int(counter.end[1]))
    cv2.line(frame, start, end, (0, 0, 255), 2)
    for t in tracks:
        x1, y1, x2, y2 = (int(v) for v in t.bbox)
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 0), 2)
    return frame
