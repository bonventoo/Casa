from __future__ import annotations

from pathlib import Path
from typing import Any

try:
    import cv2
except ImportError:  # pragma: no cover
    cv2 = None


class VideoStore:
    def __init__(self, base_dir: str = "storage") -> None:
        self.base = Path(base_dir)
        (self.base / "continuous").mkdir(parents=True, exist_ok=True)
        (self.base / "events").mkdir(parents=True, exist_ok=True)

    def write_event_clip(self, camera_id: str, filename: str, frames: list[Any], fps: int = 24) -> str:
        output = self.base / "events" / f"{camera_id}_{filename}.mp4"
        if not frames or cv2 is None:
            output.write_text("video-disabled-or-empty")
            return str(output)

        h, w = frames[0].shape[:2]
        writer = cv2.VideoWriter(str(output), cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
        for frame in frames:
            writer.write(frame)
        writer.release()
        return str(output)
