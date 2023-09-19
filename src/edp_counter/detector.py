"""Encapsulation du detecteur YOLOv8 (Ultralytics)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple


@dataclass
class Track:
    """Un objet detecte sur une image."""

    track_id: int
    class_id: int
    confidence: float
    bbox: Tuple[float, float, float, float]

    @property
    def centroid(self) -> Tuple[float, float]:
        x1, y1, x2, y2 = self.bbox
        return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)


class YoloDetector:
    """Detecte les EDP a l'aide d'un modele YOLOv8 (sans suivi pour l'instant)."""

    def __init__(self, model_path: str, target_classes: Optional[Sequence[int]] = None,
                 confidence: float = 0.4) -> None:
        from ultralytics import YOLO
        self.model = YOLO(model_path)
        self.target_classes = set(target_classes) if target_classes else None
        self.confidence = confidence

    def detect(self, frame) -> List[Track]:
        results = self.model(frame, conf=self.confidence, verbose=False)
        tracks: List[Track] = []
        if not results:
            return tracks
        boxes = results[0].boxes
        classes = boxes.cls.int().cpu().tolist()
        confs = boxes.conf.cpu().tolist()
        xyxy = boxes.xyxy.cpu().tolist()
        for i, (cls, conf, box) in enumerate(zip(classes, confs, xyxy)):
            if self.target_classes is not None and cls not in self.target_classes:
                continue
            tracks.append(Track(i, int(cls), float(conf), tuple(box)))
        return tracks
