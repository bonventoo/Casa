from __future__ import annotations

import asyncio
from time import perf_counter

from camera_service.buffer import CircularFrameBuffer
from camera_service.stream_reader import RTSPStreamReader
from camera_service.watchdog import StreamWatchdog
from common.event_bus import AsyncEventBus
from common.models import CameraConfig, FramePacket, HealthSnapshot


class CameraWorker:
    def __init__(self, config: CameraConfig, bus: AsyncEventBus) -> None:
        self.config = config
        self.bus = bus
        self.reader = RTSPStreamReader(config.rtsp_url)
        self.buffer = CircularFrameBuffer(max_frames=300)
        self.watchdog = StreamWatchdog(timeout_s=10)
        self._running = True

    async def run(self) -> None:
        frame_count = 0
        started = perf_counter()
        for frame in self.reader.frames():
            if not self._running:
                break
            self.watchdog.beat()
            self.buffer.append(frame)
            frame_count += 1
            await self.bus.publish("camera.frames", FramePacket(camera_id=self.config.id, frame=frame))
            if frame_count % 30 == 0:
                elapsed = max(perf_counter() - started, 1e-3)
                await self.bus.publish(
                    "health.metrics",
                    HealthSnapshot(
                        service=f"camera:{self.config.id}",
                        ts=FramePacket(camera_id=self.config.id, frame=None).ts,
                        metrics={"fps": frame_count / elapsed, "stale": self.watchdog.is_stale()},
                    ),
                )
            await asyncio.sleep(0)

    def stop(self) -> None:
        self._running = False
