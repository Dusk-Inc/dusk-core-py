import unittest

from functions.bytes import (
    HexValidationError,
    concat_bytes,
    from_base64,
    from_base64_url,
    from_hex,
    to_array_buffer,
    to_base64,
    to_base64_url,
    to_hex,
    to_utf8,
)


class TestBytes(unittest.TestCase):
    def test_domain__to_utf8__encodes_bytes(self) -> None:
        self.assertEqual(to_utf8("hi"), bytes([104, 105]))

    def test_domain__hex__roundtrips(self) -> None:
        bytes_value = bytes([1, 2, 255])
        hex_value = to_hex(bytes_value)
        self.assertEqual(hex_value, "0102ff")
        self.assertEqual(from_hex(hex_value), bytes_value)

    def test_boundary__hex_expected_length__enforced(self) -> None:
        with self.assertRaisesRegex(HexValidationError, "hex must be 4 hex characters\\."):
            from_hex("00", {"label": "hex", "expectedLength": 4})

    def test_chaos__hex_invalid__throws(self) -> None:
        with self.assertRaisesRegex(HexValidationError, "hex is not valid hex\\."):
            from_hex("zz", {"label": "hex"})

    def test_domain__base64__roundtrips(self) -> None:
        bytes_value = bytes([72, 105])
        encoded = to_base64(bytes_value)
        self.assertEqual(from_base64(encoded), bytes_value)

    def test_domain__base64url__roundtrips(self) -> None:
        input_value = '{"a":"+/="}'
        encoded = to_base64_url(input_value)
        decoded = from_base64_url(encoded)
        self.assertEqual(decoded, input_value)

    def test_domain__concat_bytes__concats(self) -> None:
        self.assertEqual(concat_bytes(bytes([1, 2]), bytes([3])), bytes([1, 2, 3]))

    def test_boundary__to_array_buffer__returns_copy(self) -> None:
        raw = bytes([1, 2, 3, 4])
        view = raw[1:3]
        copied = to_array_buffer(view)
        self.assertEqual(copied, bytes([2, 3]))
        self.assertIsNot(copied, view)
