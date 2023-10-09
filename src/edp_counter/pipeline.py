"""Pipeline principal : lecture video -> detection/suivi -> comptage -> stockage."""
from __future__ import annotations

from typing import Optional, Union

import cv2

from .config import Config
from .counter import LineCounter
from .detector import YoloDetector
from .fps import FpsMeter
from .storage import CountStorage
from .visualization import draw_overlay


class CountingPipeline:
    """Assemble les composants et traite un flux video de bout en bout."""

    def __init__(self, config: Config) -> None:
        self.cfg = config
        self.detector = YoloDetector(
            config.get("model", default="yolov8n.pt"),
            target_classes=config.get("detection", "target_classes"),
            tracker=config.get("detection", "tracker", default="bytetrack.yaml"),
            confidence=config.get("detection", "confidence", default=0.4),
        )
        line = config.get("counting_line", default={"start": [0, 0], "end": [0, 0]})
        self.counter = LineCounter(tuple(line["start"]), tuple(line["end"]))
        self.storage = CountStorage(
            config.get("storage", "output_dir", default="output"),
            config.get("storage", "sampling_minutes", default=60),
        )
        resize = config.get("processing", "resize", default=None)
        self.resize = tuple(resize) if resize else None
        self.frame_skip = config.get("processing", "frame_skip", default=1)
        self.view = config.get("display", "view", default=True)
        self.show_fps = config.get("display", "show_fps", default=True)

    def run(self, source: Optional[Union[int, str]] = None) -> LineCounter:
        """Traite la source video jusqu'a la fin (ou jusqu'a la touche 'q')."""
        if source is None:
            source = self.cfg.get("source", default=0)
        cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            raise RuntimeError(f"Impossible d'ouvrir la source video : {source!r}")

        fps_meter = FpsMeter()
        frame_idx = 0
        try:
            while cap.isOpened():
                ok, frame = cap.read()
                if not ok:
                    break
                frame_idx += 1
                if self.frame_skip > 1 and frame_idx % self.frame_skip != 0:
                    continue
                if self.resize:
                    frame = cv2.resize(frame, self.resize)

                tracks = self.detector.track(frame)
                for t in tracks:
                    direction = self.counter.update(t.track_id, t.centroid)
                    if direction != 0:
                        self.storage.log_event(t.track_id, t.class_id, direction)

                if self.view:
                    fps = fps_meter.tick() if self.show_fps else None
                    draw_overlay(frame, tracks, self.counter, fps)
                    cv2.imshow("Comptage EDP", frame)
                    if cv2.waitKey(1) & 0xFF == ord("q"):
                        break
        finally:
            self.storage.flush()
            cap.release()
            cv2.destroyAllWindows()
        return self.counter
