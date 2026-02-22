from datetime import datetime, timezone


def _parse_datetime(value: str) -> datetime:
    normalized = value.replace("Z", "+00:00")
    return datetime.fromisoformat(normalized)


def to_iso(value: datetime | str) -> str:
    parsed = _parse_datetime(value) if isinstance(value, str) else value
    utc = parsed.astimezone(timezone.utc)
    milliseconds = utc.microsecond // 1000
    return utc.strftime("%Y-%m-%dT%H:%M:%S") + f".{milliseconds:03d}Z"
