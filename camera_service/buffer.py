from __future__ import annotations

from collections import deque
from threading import Lock
from typing import Any, Iterable, List


class CircularFrameBuffer:
    def __init__(self, max_frames: int = 300) -> None:
        self._frames: deque[Any] = deque(maxlen=max_frames)
        self._lock = Lock()

    def append(self, frame: Any) -> None:
        with self._lock:
            self._frames.append(frame)

    def snapshot(self) -> List[Any]:
        with self._lock:
            return list(self._frames)

    def consume(self) -> Iterable[Any]:
        for frame in self.snapshot():
            yield frame

    def __len__(self) -> int:
        return len(self._frames)
