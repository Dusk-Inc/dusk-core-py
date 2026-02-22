def read_boolean(value: str | None, fallback: bool) -> bool:
    if value is None:
        return fallback
    return value.lower() == "true"


def read_number(value: str | None, fallback: int) -> int:
    if value is None:
        return fallback
    try:
        parsed = int(value)
        return parsed if parsed > 0 else fallback
    except (TypeError, ValueError):
        return fallback


def normalize_pem(value: str | None) -> str | None:
    if not value:
        return None
    return value.replace("\\n", "\n")


def normalize_string_list(input_values: list[str]) -> list[str]:
    normalized = [entry.strip() for entry in input_values]
    filtered = [entry for entry in normalized if len(entry) > 0]
    return sorted(list(dict.fromkeys(filtered)))


def read_csv_list(value: str | None, fallback: list[str]) -> list[str]:
    if value is None:
        return list(fallback)

    normalized = normalize_string_list(value.split(","))
    if len(normalized) == 0:
        return list(fallback)
    return normalized
