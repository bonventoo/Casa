from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from common.models import EventQuery, RuleResult, VisionEvent


class EventIndexStore:
    def __init__(self, path: str = "storage/index.db") -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        self._init_db()

    def _init_db(self) -> None:
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                camera_id TEXT,
                event_type TEXT,
                ts TEXT,
                payload TEXT,
                track_id TEXT
            )
            """
        )
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                camera_id TEXT,
                alert_type TEXT,
                ts TEXT,
                reasons TEXT
            )
            """
        )
        self.conn.commit()

    def save_event(self, event: VisionEvent) -> None:
        self.conn.execute(
            "INSERT INTO events(camera_id,event_type,ts,payload,track_id) VALUES (?,?,?,?,?)",
            (event.camera_id, event.event_type, event.ts.isoformat(), str(event.payload), event.track_id),
        )
        self.conn.commit()

    def save_alert(self, alert: RuleResult) -> None:
        self.conn.execute(
            "INSERT INTO alerts(camera_id,alert_type,ts,reasons) VALUES (?,?,?,?)",
            (
                alert.source_event.camera_id,
                alert.alert_type,
                alert.source_event.ts.isoformat(),
                ",".join(alert.reasons),
            ),
        )
        self.conn.commit()

    def list_events(self, query: EventQuery) -> list[dict[str, Any]]:
        sql = "SELECT camera_id,event_type,ts,payload,track_id FROM events WHERE 1=1"
        params: list[Any] = []
        if query.camera_id:
            sql += " AND camera_id=?"
            params.append(query.camera_id)
        if query.event_type:
            sql += " AND event_type=?"
            params.append(query.event_type)
        sql += " ORDER BY id DESC LIMIT ?"
        params.append(query.limit)
        rows = self.conn.execute(sql, params).fetchall()
        return [
            {"camera_id": r[0], "event_type": r[1], "ts": r[2], "payload": r[3], "track_id": r[4]}
            for r in rows
        ]
