from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from random import random
from typing import Any, Iterable, List

from common.models import FramePacket, Track, VisionEvent


@dataclass
class Detector:
    confidence_threshold: float = 0.85

    def detect(self, frame: Any) -> list[Track]:
        if random() > 0.7:
            return [Track(id="temp", label="person", confidence=0.9, bbox=(10, 10, 120, 240))]
        return []


@dataclass
class Tracker:
    _next_id: int = 1

    def update(self, detections: list[Track]) -> list[Track]:
        tracks: list[Track] = []
        for det in detections:
            tracks.append(Track(id=str(self._next_id), label=det.label, confidence=det.confidence, bbox=det.bbox))
            self._next_id += 1
        return tracks


class VisionPipeline:
    def __init__(self) -> None:
        self.detector = Detector()
        self.tracker = Tracker()

    def process(self, packet: FramePacket) -> Iterable[VisionEvent]:
        detections = self.detector.detect(packet.frame)
        tracks = self.tracker.update(detections)
        events: List[VisionEvent] = []
        for track in tracks:
            if track.label == "person" and track.confidence >= self.detector.confidence_threshold:
                events.append(
                    VisionEvent(
                        camera_id=packet.camera_id,
                        event_type="PERSON_DETECTED",
                        track_id=track.id,
                        ts=datetime.utcnow(),
                        payload={"bbox": track.bbox, "confidence": track.confidence},
                    )
                )
        return events
