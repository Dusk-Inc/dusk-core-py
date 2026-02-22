from typing import Callable, TypedDict


class ApiErrorPayload(TypedDict, total=False):
    code: str
    message: str


class ApiErrorInput(TypedDict):
    code: str
    message: str
    status: int


ApiErrorFactory = Callable[[ApiErrorInput], Exception]
