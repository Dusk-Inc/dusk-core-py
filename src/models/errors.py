from dataclasses import dataclass
from typing import Any

from tokens.errors import (
    ERROR_CATEGORY,
    ERROR_CATEGORY_BY_CODE,
    ERROR_CODE,
    ERROR_MESSAGE_BY_CODE,
    ERROR_RETRYABLE_BY_CODE,
)

ErrorDetails = dict[str, Any]


class ErrorModel(Exception):
    def __init__(
        self,
        code: str,
        message: str | None = None,
        category: str | None = None,
        retryable: bool | None = None,
        details: ErrorDetails | None = None,
        http_status: int | None = None,
        cause_code: str | None = None,
        correlation_id: str | None = None,
    ) -> None:
        resolved_message = message
        if resolved_message is None:
            resolved_message = ERROR_MESSAGE_BY_CODE.get(code, "An error occurred.")
        super().__init__(resolved_message)
        self.name = "ErrorModel"
        self.code = code
        self.category = category if category is not None else ERROR_CATEGORY_BY_CODE.get(code, ERROR_CATEGORY["Internal"])
        self.retryable = retryable if retryable is not None else ERROR_RETRYABLE_BY_CODE.get(code, False)
        self.details = details
        self.http_status = http_status
        self.cause_code = cause_code
        self.correlation_id = correlation_id
        self.message = resolved_message


@dataclass
class ErrorEnvelopePayload:
    code: str
    category: str
    message: str
    retryable: bool
    details: ErrorDetails | None = None
    correlationId: str | None = None
    causeCode: str | None = None


@dataclass
class ErrorEnvelope:
    ok: bool
    error: ErrorEnvelopePayload


@dataclass
class UnknownErrorInput:
    message: str | None = None
    details: ErrorDetails | None = None
    correlationId: str | None = None
    causeCode: str | None = None


class DataNotFoundError(ErrorModel):
    def __init__(self, message: str) -> None:
        super().__init__(ERROR_CODE["NotFound"], message)
        self.name = "DataNotFoundError"


class DataConflictError(ErrorModel):
    def __init__(self, message: str) -> None:
        super().__init__(ERROR_CODE["Conflict"], message)
        self.name = "DataConflictError"


class DataDatabaseError(ErrorModel):
    def __init__(self, message: str) -> None:
        super().__init__(ERROR_CODE["DatabaseError"], message)
        self.name = "DataDatabaseError"
