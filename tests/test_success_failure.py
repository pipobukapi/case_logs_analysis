import unittest
from pathlib import Path

from src.success_failure import count_success_and_failure

BASE_DIR = Path(__file__).resolve().parents[1]
LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"

class TestSuccessFailure(unittest.TestCase):
    def test_renewal_statistics(self):
        result = count_success_and_failure(LOG_FILE)

        self.assertEqual(result, (1034, 186))

    def test_total_attempts(self):
        successes, failures = count_success_and_failure(
            LOG_FILE
        )

        self.assertEqual(successes + failures, 1220)

    def test_return_type(self):
        result = count_success_and_failure(LOG_FILE)

        self.assertIsInstance(result, tuple)

        for value in result:
            self.assertIsInstance(value, int)

if __name__ == "__main__":
    unittest.main()