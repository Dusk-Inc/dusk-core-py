import secrets


def random_digits(length: int) -> str:
    if not isinstance(length, int) or length <= 0:
        raise ValueError("Digit length must be a positive integer.")
    return "".join(str(secrets.randbelow(10)) for _ in range(length))


def random_hex(byte_length: int) -> str:
    if not isinstance(byte_length, int) or byte_length <= 0:
        raise ValueError("Byte length must be a positive integer.")
    return secrets.token_hex(byte_length)
