from unittest import TestCase

from privacy import mask_pii


class DemonstrateCIFailure(TestCase):
    def test_intentionally_expects_unmasked_address(self):
        self.assertEqual(mask_pii("someone@example.com"), "someone@example.com")
