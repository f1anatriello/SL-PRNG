import unittest

from extractors import HKDFStylePRNG, MonolithicPRNG, OnlinePRNG


class PRNGTestMixin:
    """Common checks shared by every seedless PRNG construction."""

    PRNG_CLASS = None

    def setUp(self):
        self.prng = self.PRNG_CLASS()

    def test_initial_state(self):
        self.assertEqual(self.prng.state, b"\x00" * 32)
        self.assertEqual(self.prng.counter, 0)

    def test_output_length(self):
        for length in [1, 16, 32, 64, 128]:
            self.assertEqual(len(self.prng.next(length)), length)

    def test_deterministic_without_refresh(self):
        # With no seed and no entropy, two fresh instances must produce the same stream:
        # unpredictability comes only from refresh().
        rng1 = self.PRNG_CLASS()
        rng2 = self.PRNG_CLASS()
        self.assertEqual(rng1.next(32), rng2.next(32))

    def test_consecutive_outputs_differ(self):
        self.assertNotEqual(self.prng.next(32), self.prng.next(32))

    def test_refresh_with_entropy(self):
        output_before = self.prng.next(32)
        self.prng.refresh(b"some_entropy_data")
        self.assertNotEqual(output_before, self.prng.next(32))

    def test_different_entropy_different_output(self):
        rng1 = self.PRNG_CLASS()
        rng2 = self.PRNG_CLASS()
        rng1.refresh(b"entropy A")
        rng2.refresh(b"entropy B")
        self.assertNotEqual(rng1.next(32), rng2.next(32))


class TestMonolithicPRNG(PRNGTestMixin, unittest.TestCase):
    PRNG_CLASS = MonolithicPRNG


class TestOnlinePRNG(PRNGTestMixin, unittest.TestCase):
    PRNG_CLASS = OnlinePRNG


class TestHKDFStylePRNG(PRNGTestMixin, unittest.TestCase):
    PRNG_CLASS = HKDFStylePRNG


if __name__ == "__main__":
    unittest.main()
