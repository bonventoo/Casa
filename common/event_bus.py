from __future__ import annotations

import asyncio
from collections import defaultdict
from typing import Any, AsyncIterator, DefaultDict


class AsyncEventBus:
    """In-memory async event bus with topic fan-out semantics."""

    def __init__(self) -> None:
        self._topics: DefaultDict[str, list[asyncio.Queue[Any]]] = defaultdict(list)

    def subscribe(self, topic: str) -> asyncio.Queue[Any]:
        queue: asyncio.Queue[Any] = asyncio.Queue(maxsize=1000)
        self._topics[topic].append(queue)
        return queue

    async def publish(self, topic: str, message: Any) -> None:
        for queue in self._topics.get(topic, []):
            if queue.full():
                _ = queue.get_nowait()
            await queue.put(message)

    async def stream(self, topic: str) -> AsyncIterator[Any]:
        queue = self.subscribe(topic)
        while True:
            yield await queue.get()
