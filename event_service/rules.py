from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Dict

from common.models import RuleResult, VisionEvent


@dataclass
class RuntimeContext:
    quiet_hours_start: int = 22
    quiet_hours_end: int = 6

    def is_after_hours(self, ts: datetime) -> bool:
        hour = ts.hour
        return hour >= self.quiet_hours_start or hour < self.quiet_hours_end


@dataclass
class RuleEngine:
    loitering_seconds: int = 15
    _seen_tracks: Dict[str, datetime] = field(default_factory=dict)

    def evaluate(self, event: VisionEvent, context: RuntimeContext) -> list[RuleResult]:
        results: list[RuleResult] = []
        if event.event_type == "PERSON_DETECTED" and context.is_after_hours(event.ts):
            results.append(RuleResult(alert_type="ALERT_INTRUSION", source_event=event, reasons=["person_after_hours"]))

        if event.track_id:
            first_seen = self._seen_tracks.setdefault(event.track_id, event.ts)
            if event.ts - first_seen >= timedelta(seconds=self.loitering_seconds):
                results.append(RuleResult(alert_type="LOITERING_ALERT", source_event=event, reasons=["track_stationary_long"]))
        return results
