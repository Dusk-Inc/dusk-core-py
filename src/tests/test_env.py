import unittest

from functions.env import (
    normalize_pem,
    normalize_string_list,
    read_boolean,
    read_csv_list,
    read_number,
)


class TestEnv(unittest.TestCase):
    def test_domain__read_boolean__true_string(self) -> None:
        self.assertTrue(read_boolean("true", False))

    def test_boundary__read_boolean__undefined_uses_fallback(self) -> None:
        self.assertTrue(read_boolean(None, True))

    def test_complement__read_boolean__non_true_string_false(self) -> None:
        self.assertFalse(read_boolean("yes", True))

    def test_domain__read_number__positive_int_string(self) -> None:
        self.assertEqual(read_number("42", 7), 42)

    def test_boundary__read_number__undefined_uses_fallback(self) -> None:
        self.assertEqual(read_number(None, 7), 7)

    def test_complement__read_number__invalid_uses_fallback(self) -> None:
        self.assertEqual(read_number("0", 7), 7)
        self.assertEqual(read_number("-2", 7), 7)
        self.assertEqual(read_number("abc", 7), 7)

    def test_domain__normalize_pem__escaped_newlines(self) -> None:
        self.assertEqual(normalize_pem("a\\nb"), "a\nb")

    def test_boundary__normalize_pem__undefined_returns_none(self) -> None:
        self.assertIsNone(normalize_pem(None))

    def test_complement__normalize_pem__empty_returns_none(self) -> None:
        self.assertIsNone(normalize_pem(""))

    def test_domain__normalize_string_list__normalizes_deduplicates_sorts(self) -> None:
        self.assertEqual(normalize_string_list([" b ", "a", "a", ""]), ["a", "b"])

    def test_domain__read_csv_list__returns_normalized_list(self) -> None:
        self.assertEqual(read_csv_list("b, a, a", ["x"]), ["a", "b"])

    def test_boundary__read_csv_list__fallback_copy(self) -> None:
        fallback = ["x", "y"]
        result = read_csv_list(None, fallback)
        self.assertEqual(result, fallback)
        self.assertIsNot(result, fallback)

    def test_complement__read_csv_list__empty_entries_returns_fallback(self) -> None:
        self.assertEqual(read_csv_list(" ,  , ", ["x"]), ["x"])
