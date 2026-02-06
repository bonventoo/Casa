from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class StreamWatchdog:
    timeout_s: int = 5
    _last_frame_ts: datetime | None = None

    def beat(self) -> None:
        self._last_frame_ts = datetime.utcnow()

    def is_stale(self) -> bool:
        if self._last_frame_ts is None:
            return True
        return datetime.utcnow() - self._last_frame_ts > timedelta(seconds=self.timeout_s)
