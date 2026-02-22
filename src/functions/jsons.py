import json
from typing import Any


def sort_json(value: Any) -> Any:
    if isinstance(value, list):
        return [sort_json(item) for item in value]

    if isinstance(value, dict):
        output: dict[str, Any] = {}
        for key in sorted(value.keys()):
            output[key] = sort_json(value[key])
        return output

    return value


def make_canonical_json(value: Any) -> str:
    return json.dumps(sort_json(value), separators=(",", ":"))


def to_json_body(value: Any) -> str:
    return json.dumps(value if value is not None else None, separators=(",", ":"))


def ensure_serializable(value: Any, label: str = "Value") -> str:
    try:
        return json.dumps(value, separators=(",", ":"))
    except (TypeError, ValueError) as error:
        raise ValueError(f"{label} must be JSON-serializable.") from error
