from typing import Any, Awaitable, Callable

TRANSFORM_PHASE = {
    "Encode": "encode",
    "Decode": "decode",
}

FieldSelector = list[str | int]
FieldValueMapper = Callable[[Any], Any | Awaitable[Any]]


class DataTransformError(Exception):
    def __init__(self, phase: str, target: str, message: str) -> None:
        super().__init__(message)
        self.name = "DataTransformError"
        self.code = "DATA_TRANSFORM_ERROR"
        self.phase = phase
        self.target = target
        self.message = message
