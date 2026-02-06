from __future__ import annotations

from common.event_bus import AsyncEventBus
from common.models import VisionEvent
from event_service.rules import RuleEngine, RuntimeContext


class EventService:
    def __init__(self, bus: AsyncEventBus) -> None:
        self.bus = bus
        self.rules = RuleEngine()
        self.context = RuntimeContext()

    async def run(self) -> None:
        queue = self.bus.subscribe("vision.events")
        while True:
            event: VisionEvent = await queue.get()
            for alert in self.rules.evaluate(event, self.context):
                await self.bus.publish("alerts", alert)
