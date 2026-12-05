from unittest import TestCase

from human_review import PENDING_REVIEW, requires_human_review


class HumanReviewTests(TestCase):
    def test_flags_sensitive_decisions(self):
        requests = (
            "Should this customer receive a loan?",
            "APPROVE A REFUND for this customer.",
        )
        for request in requests:
            with self.subTest(request=request):
                self.assertTrue(requires_human_review(request))

    def test_allows_informational_and_routine_requests(self):
        requests = (
            "Where can I find the loan FAQ?",
            "What are your support hours?",
        )
        for request in requests:
            with self.subTest(request=request):
                self.assertFalse(requires_human_review(request))

    def test_has_explicit_review_status(self):
        self.assertEqual(PENDING_REVIEW, "PENDING_REVIEW")
