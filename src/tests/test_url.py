import unittest

from functions.url import to_url


class TestURL(unittest.TestCase):
    def test_domain__to_url__absolute_path_returned_as_is(self) -> None:
        self.assertEqual(to_url("https://api.example.com/base", "https://other.example.com/p"), "https://other.example.com/p")

    def test_domain__to_url__leading_slash_joins_base_path(self) -> None:
        self.assertEqual(to_url("https://api.example.com/v1", "/users"), "https://api.example.com/v1/users")

    def test_boundary__to_url__relative_path_resolves(self) -> None:
        self.assertEqual(to_url("https://api.example.com/v1", "users"), "https://api.example.com/v1/users")
