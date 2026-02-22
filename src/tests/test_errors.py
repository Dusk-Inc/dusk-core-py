import unittest

from functions.errors import (
    is_error_model,
    map_error_code_to_http_status,
    to_error_envelope,
    to_error_model,
    to_http_status,
)
from models.errors import ErrorModel
from tokens.errors import ERROR_CATEGORY, ERROR_CODE


class TestErrors(unittest.TestCase):
    def test_domain__error_model_defaults__applies_code_based_defaults(self) -> None:
        error = ErrorModel(ERROR_CODE["RateLimited"])
        self.assertEqual(error.name, "ErrorModel")
        self.assertEqual(error.code, ERROR_CODE["RateLimited"])
        self.assertEqual(error.category, ERROR_CATEGORY["RateLimit"])
        self.assertTrue(error.retryable)
        self.assertEqual(error.message, "Too many requests were received.")

    def test_domain__error_model_custom_fields__preserves_overrides(self) -> None:
        error = ErrorModel(
            ERROR_CODE["DependencyFailure"],
            "Cache unavailable.",
            ERROR_CATEGORY["Dependency"],
            False,
            {"dependency": "redis"},
            502,
            "REDIS_DOWN",
            "req-1",
        )

        self.assertEqual(error.message, "Cache unavailable.")
        self.assertFalse(error.retryable)
        self.assertEqual(error.http_status, 502)
        self.assertEqual(error.details, {"dependency": "redis"})
        self.assertEqual(error.correlation_id, "req-1")
        self.assertEqual(error.cause_code, "REDIS_DOWN")

    def test_domain__is_error_model__returns_true_for_model(self) -> None:
        self.assertTrue(is_error_model(ErrorModel(ERROR_CODE["InternalError"])))

    def test_complement__is_error_model__returns_false_for_generic_error(self) -> None:
        self.assertFalse(is_error_model(ValueError("boom")))

    def test_domain__map_error_code_to_http_status__maps_known_codes(self) -> None:
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["InvalidInput"]), 400)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["Unauthorized"]), 401)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["Forbidden"]), 403)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["NotFound"]), 404)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["Conflict"]), 409)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["RateLimited"]), 429)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["NotImplemented"]), 501)
        self.assertEqual(map_error_code_to_http_status(ERROR_CODE["DependencyFailure"]), 503)

    def test_domain__to_http_status__override_status_wins(self) -> None:
        error = ErrorModel(ERROR_CODE["DependencyFailure"], http_status=502)
        self.assertEqual(to_http_status(error), 502)

    def test_domain__to_error_model__passes_through(self) -> None:
        input_error = ErrorModel(ERROR_CODE["NotFound"], "Certificate not found.")
        result = to_error_model(input_error)
        self.assertIs(result, input_error)

    def test_complement__to_error_model__creates_internal_error(self) -> None:
        result = to_error_model(ValueError("boom"))
        self.assertEqual(result.code, ERROR_CODE["InternalError"])
        self.assertEqual(result.message, "boom")
        self.assertEqual(result.details, {"name": "ValueError"})

    def test_domain__to_error_envelope__serializes_fields(self) -> None:
        input_error = ErrorModel(
            ERROR_CODE["Forbidden"],
            "Forbidden route.",
            None,
            None,
            {"scope": "pay:recovery"},
            None,
            "MISSING_SCOPE",
            "req-2",
        )

        envelope = to_error_envelope(input_error)
        self.assertFalse(envelope.ok)
        self.assertEqual(envelope.error.code, ERROR_CODE["Forbidden"])
        self.assertEqual(envelope.error.category, ERROR_CATEGORY["Access"])
        self.assertEqual(envelope.error.message, "Forbidden route.")
        self.assertFalse(envelope.error.retryable)
        self.assertEqual(envelope.error.correlationId, "req-2")
        self.assertEqual(envelope.error.causeCode, "MISSING_SCOPE")
        self.assertEqual(envelope.error.details, {"scope": "pay:recovery"})
