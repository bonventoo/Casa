from __future__ import annotations

import time
from typing import Any, Generator

try:
    import cv2
except ImportError:  # pragma: no cover - optional dependency
    cv2 = None


class RTSPStreamReader:
    """Robust RTSP reader with reconnection support."""

    def __init__(self, rtsp_url: str, reconnect_delay: float = 2.0) -> None:
        self.rtsp_url = rtsp_url
        self.reconnect_delay = reconnect_delay
        self.cap = None

    def _open(self) -> None:
        if cv2 is None:
            return
        self.cap = cv2.VideoCapture(self.rtsp_url, cv2.CAP_FFMPEG)

    def frames(self) -> Generator[Any, None, None]:
        if self.cap is None:
            self._open()

        while True:
            if cv2 is None:
                yield {"synthetic": True, "ts": time.time()}
                time.sleep(0.05)
                continue

            ret, frame = self.cap.read()
            if not ret:
                time.sleep(self.reconnect_delay)
                self.cap.release()
                self._open()
                continue
            yield frame
