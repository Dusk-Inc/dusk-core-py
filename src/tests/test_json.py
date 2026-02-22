import unittest

from functions.jsons import make_canonical_json, sort_json


class TestJSON(unittest.TestCase):
    def test_domain__sort_json__sorts_object_keys(self) -> None:
        input_data = {"b": 2, "a": 1}
        self.assertEqual(sort_json(input_data), {"a": 1, "b": 2})

    def test_domain__sort_json__sorts_nested_recursively(self) -> None:
        input_data = {"b": {"d": 4, "c": 3}, "a": ["z", "y"]}
        self.assertEqual(sort_json(input_data), {"a": ["z", "y"], "b": {"c": 3, "d": 4}})

    def test_boundary__sort_json__array_maps_items(self) -> None:
        input_data = [{"b": 2, "a": 1}]
        self.assertEqual(sort_json(input_data), [{"a": 1, "b": 2}])

    def test_complement__sort_json__primitive_pass_through(self) -> None:
        self.assertEqual(sort_json(42), 42)

    def test_domain__make_canonical_json__stringifies_sorted(self) -> None:
        input_data = {"b": 2, "a": 1}
        self.assertEqual(make_canonical_json(input_data), '{"a":1,"b":2}')
