from typing import Callable


def get_header_value(headers: dict[str, object], name: str) -> str | None:
    value = headers.get(name)

    if isinstance(value, list):
        raise ValueError(f"Multiple values provided for header: {name}")

    if isinstance(value, str):
        return value

    return None


def ensure_fetch(fetcher: Callable[..., object] | None = None) -> Callable[..., object]:
    if fetcher is None:
        raise ValueError("Fetch is not available.")
    return fetcher
