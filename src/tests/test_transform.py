import unittest

from functions.transform import map_field_selectors, to_error_message, to_unique_keys
from models.transform import DataTransformError, TRANSFORM_PHASE


class TestTransform(unittest.IsolatedAsyncioTestCase):
    async def test_domain__map_field_selectors__maps_selected_values(self) -> None:
        input_data = {
            "pin": {
                "verifierHex": "aa",
                "saltB64": "bb",
            },
            "metadata": {"keep": "yes"},
        }

        output = await map_field_selectors(
            input_data,
            [["pin", "verifierHex"], ["pin", "saltB64"]],
            lambda value: f"sealed:{value}",
        )

        self.assertEqual(
            output,
            {
                "pin": {
                    "verifierHex": "sealed:aa",
                    "saltB64": "sealed:bb",
                },
                "metadata": {"keep": "yes"},
            },
        )

    async def test_boundary__map_field_selectors__missing_selector_skips(self) -> None:
        input_data = {"pin": {"verifierHex": "aa"}}
        output = await map_field_selectors(input_data, [["pin", "saltB64"]], lambda value: f"sealed:{value}")
        self.assertEqual(output, input_data)

    async def test_complement__map_field_selectors__root_selector_maps_whole_input(self) -> None:
        input_data = {"value": "plain"}
        output = await map_field_selectors(input_data, [[]], lambda value: {"wrapped": value})
        self.assertEqual(output, {"wrapped": input_data})

    async def test_chaos__map_field_selectors__mapper_error_bubbles_up(self) -> None:
        input_data = {"value": "plain"}

        def throw_mapper(_: object) -> object:
            raise ValueError("boom")

        with self.assertRaisesRegex(ValueError, "boom"):
            await map_field_selectors(input_data, [["value"]], throw_mapper)

    def test_domain__data_transform_error__sets_typed_fields(self) -> None:
        error = DataTransformError(TRANSFORM_PHASE["Decode"], "my_service.my_method", "Transform failed.")
        self.assertEqual(error.name, "DataTransformError")
        self.assertEqual(error.code, "DATA_TRANSFORM_ERROR")
        self.assertEqual(error.phase, TRANSFORM_PHASE["Decode"])
        self.assertEqual(error.target, "my_service.my_method")
        self.assertEqual(str(error), "Transform failed.")

    def test_domain__to_error_message__returns_error_message(self) -> None:
        self.assertEqual(to_error_message(ValueError("boom")), "boom")

    def test_complement__to_error_message__non_error_returns_unknown(self) -> None:
        self.assertEqual(to_error_message("boom"), "unknown")

    def test_domain__to_unique_keys__deduplicates(self) -> None:
        self.assertEqual(to_unique_keys(["a", "b"], ["b", "c"]), ["a", "b", "c"])

    def test_boundary__to_unique_keys__empty_arrays_returns_empty(self) -> None:
        self.assertEqual(to_unique_keys([], []), [])
