from __future__ import annotations

from common.event_bus import AsyncEventBus
from common.models import RuleResult, VisionEvent
from storage_service.index_store import EventIndexStore


class StorageService:
    def __init__(self, bus: AsyncEventBus, store: EventIndexStore | None = None) -> None:
        self.bus = bus
        self.store = store or EventIndexStore()

    async def run(self) -> None:
        events_queue = self.bus.subscribe("vision.events")
        alerts_queue = self.bus.subscribe("alerts")
        while True:
            if not events_queue.empty():
                event: VisionEvent = await events_queue.get()
                self.store.save_event(event)
            if not alerts_queue.empty():
                alert: RuleResult = await alerts_queue.get()
                self.store.save_alert(alert)
            await self.bus.publish("storage.heartbeat", {"ok": True})
