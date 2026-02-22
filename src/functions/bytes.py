import base64


class HexValidationError(ValueError):
    pass


def to_utf8(value: str) -> bytes:
    return value.encode("utf-8")


def from_utf8(bytes_value: bytes) -> str:
    return bytes_value.decode("utf-8")


def to_hex(bytes_value: bytes) -> str:
    return bytes_value.hex()


def from_hex(value: str, options: dict[str, object] | None = None) -> bytes:
    resolved_options = options or {}
    label = resolved_options.get("label") if isinstance(resolved_options.get("label"), str) else "value"
    expected_length = resolved_options.get("expectedLength")

    if len(value) % 2 != 0:
        raise HexValidationError(f"{label} is not valid hex.")

    try:
        decoded = bytes.fromhex(value)
    except ValueError as error:
        raise HexValidationError(f"{label} is not valid hex.") from error

    if isinstance(expected_length, int) and len(value) != expected_length:
        raise HexValidationError(f"{label} must be {expected_length} hex characters.")

    return decoded


def to_base64(bytes_value: bytes) -> str:
    return base64.b64encode(bytes_value).decode("ascii")


def from_base64(value: str) -> bytes:
    return base64.b64decode(value.encode("ascii"))


def to_base64_url(value: str) -> str:
    return base64.urlsafe_b64encode(value.encode("utf-8")).decode("ascii").rstrip("=")


def from_base64_url(value: str) -> str:
    padding = "=" * ((4 - (len(value) % 4)) % 4)
    decoded = base64.urlsafe_b64decode((value + padding).encode("ascii"))
    return decoded.decode("utf-8")


def concat_bytes(first: bytes, second: bytes) -> bytes:
    return first + second


def to_array_buffer(bytes_value: bytes) -> bytes:
    return memoryview(bytes_value).tobytes()
