"""Append event metadata only to the local JSON Lines audit file."""

import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import UUID

EVENT_TYPES = frozenset({
    "request_received", "pii_masking", "human_review",
    "ai_response", "governance_control",
})


class AuditLogger:
    def __init__(self, path):
        self.path = Path(path)

    def log(self, event: str, request_id: str) -> None:
        if event not in EVENT_TYPES:
            raise ValueError("Unknown audit event")
        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event": event,
            "request_id": str(UUID(request_id)),
        }
        with self.path.open("a", encoding="utf-8") as output:
            output.write(json.dumps(record) + "\n")
