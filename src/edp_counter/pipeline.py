"""Pipeline de traitement video (version initiale)."""
from __future__ import annotations

from typing import Optional, Union

import cv2

from .config import Config
from .counter import LineCounter
from .detector import YoloDetector
from .visualization import draw_overlay


class CountingPipeline:
    """Traite un flux video : detection puis comptage sur une ligne."""

    def __init__(self, config: Config) -> None:
        self.cfg = config
        self.detector = YoloDetector(
            config.get("model", default="yolov8n.pt"),
            target_classes=config.get("detection", "target_classes"),
            confidence=config.get("detection", "confidence", default=0.4),
        )
        line = config.get("counting_line", default={"start": [0, 0], "end": [0, 0]})
        self.counter = LineCounter(tuple(line["start"]), tuple(line["end"]))
        resize = config.get("processing", "resize", default=None)
        self.resize = tuple(resize) if resize else None

    def run(self, source: Optional[Union[int, str]] = None) -> LineCounter:
        if source is None:
            source = self.cfg.get("source", default=0)
        cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            raise RuntimeError(f"Impossible d'ouvrir la source video : {source!r}")
        try:
            while cap.isOpened():
                ok, frame = cap.read()
                if not ok:
                    break
                if self.resize:
                    frame = cv2.resize(frame, self.resize)
                tracks = self.detector.detect(frame)
                for t in tracks:
                    self.counter.update(t.track_id, t.centroid)
                draw_overlay(frame, tracks, self.counter)
                cv2.imshow("Comptage EDP", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            cap.release()
            cv2.destroyAllWindows()
        return self.counter
