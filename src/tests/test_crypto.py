import unittest

from functions.crypto import random_digits, random_hex
from tokens.regex import REGEX_HEX, REGEX_PIN_6_DIGITS


class TestCrypto(unittest.TestCase):
    def test_domain__random_digits__returns_requested_length(self) -> None:
        value = random_digits(6)
        self.assertEqual(len(value), 6)
        self.assertIsNotNone(REGEX_PIN_6_DIGITS.match(value))

    def test_complement__random_digits__rejects_non_positive(self) -> None:
        with self.assertRaisesRegex(ValueError, "Digit length must be a positive integer\\."):
            random_digits(0)

    def test_domain__random_hex__returns_hex_with_expected_length(self) -> None:
        value = random_hex(16)
        self.assertEqual(len(value), 32)
        self.assertIsNotNone(REGEX_HEX.match(value))
