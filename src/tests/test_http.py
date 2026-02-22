import unittest

from functions.http import get_header_value


class TestHTTP(unittest.TestCase):
    def test_domain__get_header_value__returns_string(self) -> None:
        headers = {"x-test": "alpha"}
        self.assertEqual(get_header_value(headers, "x-test"), "alpha")

    def test_boundary__get_header_value__missing_header_returns_none(self) -> None:
        headers: dict[str, object] = {}
        self.assertIsNone(get_header_value(headers, "x-test"))

    def test_complement__get_header_value__multiple_values_throws(self) -> None:
        headers = {"x-test": ["alpha", "beta"]}
        with self.assertRaisesRegex(ValueError, "Multiple values provided for header: x-test"):
            get_header_value(headers, "x-test")
