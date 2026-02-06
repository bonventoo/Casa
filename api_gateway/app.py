from __future__ import annotations

from dataclasses import asdict
from typing import Any

from fastapi import FastAPI, WebSocket

from common.models import CameraConfig, EventQuery
from storage_service.index_store import EventIndexStore


class APIGateway:
    def __init__(self, cameras: list[CameraConfig], store: EventIndexStore) -> None:
        self.app = FastAPI(title="Casa Surveillance API")
        self.cameras = cameras
        self.store = store
        self._register_routes()

    def _register_routes(self) -> None:
        @self.app.get("/cameras")
        def list_cameras() -> list[dict[str, Any]]:
            return [asdict(cam) for cam in self.cameras]

        @self.app.get("/events")
        def list_events(camera_id: str | None = None, event_type: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
            return self.store.list_events(EventQuery(camera_id=camera_id, event_type=event_type, limit=limit))

        @self.app.post("/camera/{camera_id}/snapshot")
        def snapshot(camera_id: str) -> dict[str, str]:
            return {"camera_id": camera_id, "status": "snapshot_requested"}

        @self.app.websocket("/live/{camera_id}")
        async def live_feed(websocket: WebSocket, camera_id: str) -> None:
            await websocket.accept()
            await websocket.send_json({"camera_id": camera_id, "message": "live stream placeholder"})
            await websocket.close()
