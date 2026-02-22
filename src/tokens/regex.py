import re

REGEX_HEX_64 = re.compile(r"^[a-f0-9]{64}$", re.IGNORECASE)
REGEX_BASE64_16_BYTE = re.compile(r"^[A-Za-z0-9+/]{22}==$")
REGEX_PIN_6_DIGITS = re.compile(r"^\d{6}$")
REGEX_HEX = re.compile(r"^[0-9a-f]+$", re.IGNORECASE)
REGEX_HEX_EVEN_LENGTH = REGEX_HEX

REGEX_UNICODE_MARKS_GLOBAL = re.compile(r"[\u0300-\u036f]+")
REGEX_WHITESPACE_RUNS_GLOBAL = re.compile(r"\s+")
REGEX_NON_ALPHANUMERIC_SPACE_GLOBAL = re.compile(r"[^a-z0-9 ]+", re.IGNORECASE)
REGEX_TRAILING_SLASH_GLOBAL = re.compile(r"/$")
REGEX_HYPHEN_GLOBAL = re.compile(r"-")
