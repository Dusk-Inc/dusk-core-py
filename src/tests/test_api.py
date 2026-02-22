import unittest

from functions.api import make_api_error, parse_api_error_body


class _FakeResponse:
    def __init__(self, content_type: str, status: int, payload: object) -> None:
        self.headers = {"content-type": content_type}
        self.status = status
        self._payload = payload

    def json(self) -> object:
        if isinstance(self._payload, Exception):
            raise self._payload
        return self._payload


class TestAPI(unittest.TestCase):
    def test_domain__parse_api_error_body__parses_json_shape(self) -> None:
        response = _FakeResponse("application/json", 400, {"error": "BAD_INPUT", "message": "invalid"})
        payload = parse_api_error_body(response)
        self.assertEqual(payload["code"], "BAD_INPUT")
        self.assertEqual(payload["message"], "invalid")

    def test_boundary__parse_api_error_body__non_json_returns_empty(self) -> None:
        response = _FakeResponse("text/plain", 400, {"error": "BAD_INPUT", "message": "invalid"})
        payload = parse_api_error_body(response)
        self.assertEqual(payload, {})

    def test_domain__make_api_error__uses_payload_values(self) -> None:
        response = _FakeResponse("application/json", 401, {"error": "UNAUTHORIZED", "message": "No token"})

        error = make_api_error(
            response,
            lambda input_data: ValueError(f"{input_data['code']}|{input_data['message']}|{input_data['status']}"),
            "FALLBACK",
            "Request failed.",
        )

        self.assertEqual(str(error), "UNAUTHORIZED|No token|401")

    def test_complement__make_api_error__uses_fallback_when_body_missing(self) -> None:
        response = _FakeResponse("application/json", 503, {})

        error = make_api_error(
            response,
            lambda input_data: ValueError(f"{input_data['code']}|{input_data['message']}|{input_data['status']}"),
            "FALLBACK",
            "fallback msg",
        )

        self.assertEqual(str(error), "FALLBACK|fallback msg|503")
