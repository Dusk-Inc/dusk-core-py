from datetime import datetime, timezone
import unittest

from functions.date import to_iso


class TestDate(unittest.TestCase):
    def test_domain__date_input__returns_iso_string(self) -> None:
        input_value = datetime(2026, 1, 1, 0, 0, 0, 0, tzinfo=timezone.utc)
        self.assertEqual(to_iso(input_value), "2026-01-01T00:00:00.000Z")

    def test_domain__string_input__returns_iso_string(self) -> None:
        self.assertEqual(to_iso("2026-01-01T00:00:00.000Z"), "2026-01-01T00:00:00.000Z")

    def test_boundary__offset_string__normalizes_to_utc(self) -> None:
        self.assertEqual(to_iso("2026-01-01T05:30:00.000+05:30"), "2026-01-01T00:00:00.000Z")
