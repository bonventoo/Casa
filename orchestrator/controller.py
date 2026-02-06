from __future__ import annotations

import asyncio
from datetime import datetime

from camera_service.camera import CameraWorker
from common.event_bus import AsyncEventBus
from common.models import CameraConfig
from event_service.service import EventService
from storage_service.index_store import EventIndexStore
from storage_service.service import StorageService
from vision_service.service import VisionService


class Orchestrator:
    def __init__(self, cameras: list[CameraConfig]) -> None:
        self.bus = AsyncEventBus()
        self.cameras = cameras
        self.store = EventIndexStore()
        self.camera_workers = [CameraWorker(cfg, self.bus) for cfg in cameras if cfg.enabled]
        self.vision = VisionService(self.bus)
        self.events = EventService(self.bus)
        self.storage = StorageService(self.bus, self.store)

    async def healthcheck(self) -> None:
        queue = self.bus.subscribe("health.metrics")
        while True:
            snapshot = await queue.get()
            print(f"[{datetime.utcnow().isoformat()}] HEALTH {snapshot.service}: {snapshot.metrics}")

    async def run(self) -> None:
        tasks = [
            asyncio.create_task(self.vision.run()),
            asyncio.create_task(self.events.run()),
            asyncio.create_task(self.storage.run()),
            asyncio.create_task(self.healthcheck()),
        ]
        for worker in self.camera_workers:
            tasks.append(asyncio.create_task(worker.run()))
        await asyncio.gather(*tasks)
