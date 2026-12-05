from unittest import TestCase

from privacy import mask_pii


class PrivacyTests(TestCase):
    def test_masks_email_addresses(self):
        self.assertEqual(
            mask_pii("Write to Casey <casey.smith+lab@example.com>."),
            "Write to Casey <[EMAIL]>.",
        )

    def test_masks_phone_numbers(self):
        for phone in ("+123456789", "+7 (701) 555-22-33"):
            with self.subTest(phone=phone):
                self.assertEqual(mask_pii(f"Call {phone}."), "Call [PHONE].")

    def test_masks_multiple_values_in_one_message(self):
        self.assertEqual(
            mask_pii("Send to a@example.com or b@example.org, or call +123456789."),
            "Send to [EMAIL] or [EMAIL], or call [PHONE].",
        )

    def test_preserves_text_without_detected_pii(self):
        message = "Where can I check the status of order 12345?"
        self.assertEqual(mask_pii(message), message)
