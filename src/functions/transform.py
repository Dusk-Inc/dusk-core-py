import inspect
from typing import Any

from models.transform import FieldSelector, FieldValueMapper


def _is_object_record(value: Any) -> bool:
    return isinstance(value, dict)


def _clone_value(value: Any) -> Any:
    if isinstance(value, list):
        return [_clone_value(item) for item in value]

    if _is_object_record(value):
        output: dict[str, Any] = {}
        for key, nested in value.items():
            output[key] = _clone_value(nested)
        return output

    return value


def _read_path_value(root: Any, selector: FieldSelector) -> tuple[bool, Any]:
    if len(selector) == 0:
        return True, root

    cursor: Any = root
    for segment in selector:
        if isinstance(cursor, list):
            if not isinstance(segment, int) or segment < 0 or segment >= len(cursor):
                return False, None
            cursor = cursor[segment]
            continue

        if _is_object_record(cursor):
            if not isinstance(segment, str) or segment not in cursor:
                return False, None
            cursor = cursor[segment]
            continue

        return False, None

    return True, cursor


def _write_path_value(root: Any, selector: FieldSelector, value: Any) -> Any:
    if len(selector) == 0:
        return value

    head = selector[0]
    tail = selector[1:]

    if isinstance(root, list):
        if not isinstance(head, int) or head < 0 or head >= len(root):
            return root
        copy = list(root)
        copy[head] = _write_path_value(copy[head], tail, value)
        return copy

    if _is_object_record(root):
        if not isinstance(head, str) or head not in root:
            return root
        copy = dict(root)
        copy[head] = _write_path_value(copy[head], tail, value)
        return copy

    return root


async def map_field_selectors(input_value: Any, selectors: list[FieldSelector], mapper: FieldValueMapper) -> Any:
    output = _clone_value(input_value)

    for selector in selectors:
        found, selected = _read_path_value(output, selector)
        if not found:
            continue
        mapped = mapper(selected)
        if inspect.isawaitable(mapped):
            mapped = await mapped
        output = _write_path_value(output, selector, mapped)

    return output


def to_error_message(error: Any) -> str:
    return str(error) if isinstance(error, Exception) else "unknown"


def to_unique_keys(*keys: list[str]) -> list[str]:
    output: list[str] = []
    seen: set[str] = set()

    for group in keys:
        for key in group:
            if key in seen:
                continue
            seen.add(key)
            output.append(key)

    return output
