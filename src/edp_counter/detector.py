"""Encapsulation du detecteur YOLOv8 (Ultralytics) et du suivi ByteTrack."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple


@dataclass
class Track:
    """Un objet detecte et suivi sur une image."""

    track_id: int
    class_id: int
    confidence: float
    bbox: Tuple[float, float, float, float]  # (x1, y1, x2, y2)

    @property
    def centroid(self) -> Tuple[float, float]:
        """Centre de la boite englobante."""
        x1, y1, x2, y2 = self.bbox
        return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)


class YoloDetector:
    """Detecte et suit les EDP a l'aide d'un modele YOLOv8.

    Le suivi (tracking) est delegue a Ultralytics/ByteTrack, ce qui fournit un
    identifiant stable par objet, indispensable au comptage.
    """

    def __init__(
        self,
        model_path: str,
        target_classes: Optional[Sequence[int]] = None,
        tracker: str = "bytetrack.yaml",
        confidence: float = 0.4,
    ) -> None:
        # Import differe : evite de charger torch/ultralytics tant que le
        # detecteur n'est pas reellement instancie (utile pour les tests).
        from ultralytics import YOLO

        self.model = YOLO(model_path)
        self.target_classes = set(target_classes) if target_classes else None
        self.tracker = tracker
        self.confidence = confidence

    def track(self, frame) -> List[Track]:
        """Detecte et suit les objets d'une image ; retourne la liste des EDP."""
        results = self.model.track(
            frame,
            persist=True,
            tracker=self.tracker,
            conf=self.confidence,
            verbose=False,
        )
        return self._parse(results)

    def _parse(self, results) -> List[Track]:
        """Convertit la sortie Ultralytics en une liste de ``Track`` filtree."""
        tracks: List[Track] = []
        if not results:
            return tracks
        boxes = results[0].boxes
        if boxes is None or boxes.id is None:
            return tracks
        ids = boxes.id.int().cpu().tolist()
        classes = boxes.cls.int().cpu().tolist()
        confs = boxes.conf.cpu().tolist()
        xyxy = boxes.xyxy.cpu().tolist()
        for tid, cls, conf, box in zip(ids, classes, confs, xyxy):
            if self.target_classes is not None and cls not in self.target_classes:
                continue
            tracks.append(Track(int(tid), int(cls), float(conf), tuple(box)))
        return tracks
