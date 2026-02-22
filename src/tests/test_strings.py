import unittest

from functions.strings import is_non_empty_string


class TestStrings(unittest.TestCase):
    def test_domain__is_non_empty_string__returns_true_for_non_empty(self) -> None:
        self.assertTrue(is_non_empty_string("alpha"))

    def test_boundary__is_non_empty_string__whitespace_false(self) -> None:
        self.assertFalse(is_non_empty_string("   "))

    def test_complement__is_non_empty_string__non_string_false(self) -> None:
        self.assertFalse(is_non_empty_string(42))
