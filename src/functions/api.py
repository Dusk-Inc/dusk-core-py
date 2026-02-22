import json
from typing import Any

from models.api import ApiErrorFactory, ApiErrorPayload


def _read_content_type(headers: Any) -> str:
    if headers is None:
        return ""
    if hasattr(headers, "get"):
        value = headers.get("content-type")
        if value is None:
            value = headers.get("Content-Type")
        return value if isinstance(value, str) else ""
    return ""


def parse_api_error_body(response: Any) -> ApiErrorPayload:
    if response is None:
        return {}

    content_type = _read_content_type(getattr(response, "headers", None)).lower()
    if "application/json" not in content_type:
        return {}

    try:
        if hasattr(response, "json") and callable(response.json):
            data = response.json()
        else:
            body = getattr(response, "body", None)
            if isinstance(body, bytes):
                data = json.loads(body.decode("utf-8"))
            elif isinstance(body, str):
                data = json.loads(body)
            else:
                return {}
    except Exception:
        return {}

    if not isinstance(data, dict):
        return {}

    payload: ApiErrorPayload = {}
    error_code = data.get("error")
    message = data.get("message")

    if isinstance(error_code, str):
        payload["code"] = error_code
    if isinstance(message, str):
        payload["message"] = message
    return payload


def make_api_error(
    response: Any,
    factory: ApiErrorFactory,
    fallback_code: str,
    fallback_message: str = "Request failed.",
) -> Exception:
    payload = parse_api_error_body(response)
    code = payload.get("code") or fallback_code
    message = payload.get("message") or fallback_message
    status = int(getattr(response, "status", 0) or 0)
    return factory({"code": code, "message": message, "status": status})
