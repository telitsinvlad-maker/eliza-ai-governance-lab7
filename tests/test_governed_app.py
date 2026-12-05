import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock
from uuid import UUID

from audit_logger import AuditLogger
from governed_app import handle_request


class GovernedApplicationTests(TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.log_path = Path(directory.name) / "audit.jsonl"
        self.audit = AuditLogger(self.log_path)
        self.model = Mock(return_value="Our support desk replies within one business day.")

    def read_audit(self):
        raw_log = self.log_path.read_text(encoding="utf-8")
        return raw_log, [json.loads(line) for line in raw_log.splitlines()]

    def assert_request_events(self, entries, expected_events):
        events = [entry["event"] for entry in entries]
        self.assertEqual(events[0], "request_received")
        self.assertCountEqual(events, expected_events)
        request_ids = {entry["request_id"] for entry in entries}
        self.assertEqual(len(request_ids), 1)
        UUID(request_ids.pop())

    def test_model_receives_masked_input_and_log_excludes_message(self):
        message = "Contact me at casey@example.com or +123456789 about support."
        result = handle_request(message, self.model, self.audit)

        self.model.assert_called_once_with(
            "Contact me at [EMAIL] or [PHONE] about support."
        )
        self.assertEqual(result["status"], "ANSWERED")
        self.assertEqual(result["answer"], self.model.return_value)

        raw_log, entries = self.read_audit()
        self.assertNotIn("casey@example.com", raw_log)
        self.assertNotIn("+123456789", raw_log)
        self.assertNotIn(self.model.return_value, raw_log)
        self.assert_request_events(
            entries,
            ("request_received", "pii_masking", "governance_control", "ai_response"),
        )

    def test_review_stops_before_model_and_is_audited(self):
        result = handle_request(
            "Should this customer receive a loan?", self.model, self.audit
        )

        self.model.assert_not_called()
        self.assertEqual(result["status"], "PENDING_REVIEW")
        self.assertNotIn("answer", result)

        _, entries = self.read_audit()
        self.assert_request_events(
            entries, ("request_received", "human_review", "governance_control")
        )
