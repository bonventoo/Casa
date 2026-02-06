from __future__ import annotations

import asyncio

from api_gateway.app import APIGateway
from common.models import CameraConfig
from orchestrator.controller import Orchestrator


def build_default_cameras() -> list[CameraConfig]:
    return [
        CameraConfig(id="cam01", rtsp_url="rtsp://admin:admin@127.0.0.1:554/stream1"),
        CameraConfig(id="cam02", rtsp_url="rtsp://admin:admin@127.0.0.1:554/stream2", enabled=False),
    ]


async def run_system() -> None:
    cameras = build_default_cameras()
    orchestrator = Orchestrator(cameras)
    _ = APIGateway(cameras, orchestrator.store)
    await orchestrator.run()


if __name__ == "__main__":
    asyncio.run(run_system())
