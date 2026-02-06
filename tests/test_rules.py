from datetime import datetime

from common.models import VisionEvent
from event_service.rules import RuleEngine, RuntimeContext


def test_intrusion_after_hours() -> None:
    engine = RuleEngine()
    ctx = RuntimeContext(quiet_hours_start=22, quiet_hours_end=6)
    event = VisionEvent(camera_id="cam01", event_type="PERSON_DETECTED", ts=datetime(2026, 2, 6, 23, 0), payload={})
    results = engine.evaluate(event, ctx)
    assert any(r.alert_type == "ALERT_INTRUSION" for r in results)
