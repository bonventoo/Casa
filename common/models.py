from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Tuple

BBox = Tuple[int, int, int, int]


@dataclass(slots=True)
class FramePacket:
    camera_id: str
    frame: Any
    ts: datetime = field(default_factory=datetime.utcnow)


@dataclass(slots=True)
class VisionEvent:
    camera_id: str
    event_type: str
    ts: datetime
    payload: Dict[str, Any]
    track_id: str | None = None


@dataclass(slots=True)
class Track:
    id: str
    label: str
    confidence: float
    bbox: BBox


@dataclass(slots=True)
class HealthSnapshot:
    service: str
    ts: datetime
    metrics: Dict[str, Any]


@dataclass(slots=True)
class CameraConfig:
    id: str
    rtsp_url: str
    enabled: bool = True


@dataclass(slots=True)
class EventQuery:
    camera_id: str | None = None
    event_type: str | None = None
    limit: int = 100


@dataclass(slots=True)
class RuleResult:
    alert_type: str
    source_event: VisionEvent
    reasons: List[str]
