from datetime import datetime
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from uuid import uuid4

from audit_logger import AuditLogger


class AuditLoggingTests(TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.log_path = Path(directory.name) / "audit.jsonl"
        self.audit = AuditLogger(self.log_path)

    def test_records_required_events_as_timestamped_json_lines(self):
        events = (
            "request_received",
            "pii_masking",
            "human_review",
            "ai_response",
            "governance_control",
        )
        request_id = str(uuid4())
        for event in events:
            self.audit.log(event, request_id)

        entries = [
            json.loads(line)
            for line in self.log_path.read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual([entry["event"] for entry in entries], list(events))
        for entry in entries:
            self.assertEqual(entry.keys(), {"timestamp", "event", "request_id"})
            self.assertEqual(entry["request_id"], request_id)
            timestamp = datetime.fromisoformat(entry["timestamp"].replace("Z", "+00:00"))
            self.assertIsNotNone(timestamp.utcoffset())

    def test_rejects_invalid_event_and_request_id(self):
        secret = "password=example-secret-for-test"
        with self.assertRaises(ValueError):
            self.audit.log(secret, str(uuid4()))
        with self.assertRaises(ValueError):
            self.audit.log("request_received", "casey@example.com")

        if self.log_path.exists():
            self.assertEqual(self.log_path.read_text(encoding="utf-8"), "")
