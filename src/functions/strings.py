def is_non_empty_string(value: object) -> bool:
    return isinstance(value, str) and len(value.strip()) > 0
