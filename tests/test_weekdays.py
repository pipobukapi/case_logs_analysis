import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.weekdays import (
    WEEKDAYS,
    count_renewals_by_weekday,
    sub_renewal_by_day
)

from src.success_failure import count_success_and_failure

BASE_DIR = Path(__file__).resolve().parents[1]
LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"

class TestWeekdays(unittest.TestCase):
    def test_weekdays_count(self):
        result = count_renewals_by_weekday(LOG_FILE)

        self.assertEqual(len(result), 7)

    def test_weekdays_order(self):
        result = count_renewals_by_weekday(LOG_FILE)

        self.assertEqual(tuple(result.keys()), WEEKDAYS)

    def test_total_successes(self):
        result = count_renewals_by_weekday(LOG_FILE)

        successes, _ = count_success_and_failure(LOG_FILE)

        self.assertEqual(sum(result.values()), successes)

    def test_non_negative_counts(self):
        result = count_renewals_by_weekday(LOG_FILE)

        for value in result.values():
            self.assertGreaterEqual(value, 0)

    def test_output_file(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "weekdays.txt"

            sub_renewal_by_day(LOG_FILE, output)

            self.assertTrue(output.is_file())

            content = output.read_text(encoding="utf-8")

            for day in WEEKDAYS:
                self.assertIn(f"{day}:", content)

    def test_expected_output(self):
        expected = (
            BASE_DIR / "tests" / "expected"
            / "cor_weekdays.txt"
        )

        with TemporaryDirectory() as directory:
            output = Path(directory) / "weekdays.txt"

            sub_renewal_by_day(LOG_FILE, output)

            self.assertEqual(
                output.read_text(encoding="utf-8"),
                expected.read_text(encoding="utf-8")
            )

if __name__ == "__main__":
    unittest.main()