import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from src.auto_renewal import (
    extract_daily_counts,
    cumulative_mean,
    cumulative_median,
    auto_renewal_sub
)

BASE_DIR = Path(__file__).resolve().parents[1]
LOG_FILE = BASE_DIR / "data" / "auto_purchase.log"

class TestAutoRenewal(unittest.TestCase):
    def test_daily_counts(self):
        counts = extract_daily_counts(LOG_FILE)

        self.assertEqual(counts[date(2022, 7, 19)], 1)
        self.assertEqual(counts[date(2022, 7, 20)], 0)

    def test_chronological_order(self):
        counts = extract_daily_counts(LOG_FILE)
        dates = list(counts.keys())

        self.assertEqual(dates, sorted(dates))

    def test_cumulative_mean(self):
        values = [10, 20, 30, 100, 40]
        expected = [10, 15, 20, 40, 40]

        self.assertEqual(
            cumulative_mean(values),
            expected
        )

    def test_cumulative_median(self):
        values = [10, 20, 30, 100, 40]
        expected = [10, 15, 20, 25, 30]

        self.assertEqual(
            cumulative_median(values),
            expected
        )

    def test_empty_values(self):
        self.assertEqual(cumulative_mean([]), [])
        self.assertEqual(cumulative_median([]), [])

    def test_single_value(self):
        self.assertEqual(cumulative_mean([10]), [10])
        self.assertEqual(cumulative_median([10]), [10])

    def test_equal_values(self):
        values = [5, 5, 5, 5]

        self.assertEqual(cumulative_mean(values), values)
        self.assertEqual(cumulative_median(values), values)

    def test_negative_values(self):
        values = [-10, -20, -30]

        self.assertEqual(
            cumulative_mean(values),
            [-10, -15, -20]
        )

        self.assertEqual(
            cumulative_median(values),
            [-10, -15, -20]
        )

    def test_output_file(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "auto_renewal_sub.txt"

            auto_renewal_sub(LOG_FILE, output)

            self.assertTrue(output.is_file())

            content = output.read_text(encoding="utf-8")

            self.assertIn("Среднее:", content)
            self.assertIn("Медиана:", content)

    def test_expected_output(self):
        expected = (
            BASE_DIR / "tests" / "expected"
            / "cor_auto_renewal.txt"
        )

        with TemporaryDirectory() as directory:
            output = Path(directory) / "auto_renewal_sub.txt"

            auto_renewal_sub(LOG_FILE, output)

            self.assertEqual(
                output.read_text(encoding="utf-8"),
                expected.read_text(encoding="utf-8")
            )

if __name__ == "__main__":
    unittest.main()