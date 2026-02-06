from __future__ import annotations

from common.event_bus import AsyncEventBus
from common.models import FramePacket
from vision_service.pipeline import VisionPipeline


class VisionService:
    def __init__(self, bus: AsyncEventBus) -> None:
        self.bus = bus
        self.pipeline = VisionPipeline()

    async def run(self) -> None:
        queue = self.bus.subscribe("camera.frames")
        while True:
            packet: FramePacket = await queue.get()
            for event in self.pipeline.process(packet):
                await self.bus.publish("vision.events", event)
