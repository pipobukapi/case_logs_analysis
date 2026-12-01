import unittest
from datetime import datetime

from src.parser import parse_line, classify_event, EventType

class TestParser(unittest.TestCase):
    def setUp(self):
        self.line = (
            "INFO | 2022-07-19 16:46:43,722 | "
            "file: demon_auto_purchase_bundle.py | "
            "line: 54 | "
            "[demon] Cегодня 2022-07-19, "
            "количество людей с автопродлением подписки: 1"
        )

    def test_parse_level(self):
        entry = parse_line(self.line)
        self.assertEqual(entry.level, "INFO")

    def test_parse_timestamp(self):
        entry = parse_line(self.line)

        self.assertEqual(
            entry.timestamp,
            datetime(2022, 7, 19, 16, 46, 43, 722000)
        )

    def test_parse_filename(self):
        entry = parse_line(self.line)

        self.assertEqual(
            entry.filename,
            "demon_auto_purchase_bundle.py"
        )

    def test_parse_line_number(self):
        entry = parse_line(self.line)
        self.assertEqual(entry.line_number, 54)

    def test_classify_event(self):
        entry = parse_line(self.line)

        self.assertEqual(
            classify_event(entry),
            EventType.RENEWAL_COUNT
        )

    def test_unknown_event(self):
        entry = parse_line(self.line)
        entry.message = "Неизвестное сообщение"

        self.assertEqual(
            classify_event(entry),
            EventType.UNKNOWN
        )

if __name__ == "__main__":
    unittest.main()