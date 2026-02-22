from models.errors import ErrorEnvelope, ErrorEnvelopePayload, ErrorModel, UnknownErrorInput
from tokens.errors import ERROR_CODE, ERROR_MESSAGE_BY_CODE


def is_error_model(value: object) -> bool:
    return isinstance(value, ErrorModel)


def map_error_code_to_http_status(code: str) -> int:
    if code == ERROR_CODE["InvalidInput"]:
        return 400
    if code == ERROR_CODE["Unauthorized"]:
        return 401
    if code == ERROR_CODE["Forbidden"]:
        return 403
    if code == ERROR_CODE["NotFound"]:
        return 404
    if code == ERROR_CODE["Conflict"]:
        return 409
    if code in (ERROR_CODE["RateLimited"], ERROR_CODE["RecoveryLocked"]):
        return 429
    if code == ERROR_CODE["NotImplemented"]:
        return 501
    if code in (
        ERROR_CODE["DatabaseError"],
        ERROR_CODE["StorageError"],
        ERROR_CODE["ServerError"],
        ERROR_CODE["InternalError"],
    ):
        return 500
    if code == ERROR_CODE["NetworkError"]:
        return 502
    if code in (
        ERROR_CODE["DependencyFailure"],
        ERROR_CODE["DatabaseUnavailable"],
        ERROR_CODE["Timeout"],
    ):
        return 503
    return 500


def to_error_model(value: object, fallback: UnknownErrorInput | None = None) -> ErrorModel:
    if isinstance(value, ErrorModel):
        return value

    resolved_fallback = fallback or UnknownErrorInput()

    if resolved_fallback.message is not None:
        message = resolved_fallback.message
    elif isinstance(value, Exception) and len(str(value)) > 0:
        message = str(value)
    else:
        message = ERROR_MESSAGE_BY_CODE[ERROR_CODE["InternalError"]]

    if resolved_fallback.details is not None:
        details = resolved_fallback.details
    elif isinstance(value, Exception):
        details = {"name": value.__class__.__name__}
    else:
        details = None

    return ErrorModel(
        ERROR_CODE["InternalError"],
        message,
        None,
        None,
        details,
        None,
        resolved_fallback.causeCode,
        resolved_fallback.correlationId,
    )


def to_error_envelope(value: object, fallback: UnknownErrorInput | None = None) -> ErrorEnvelope:
    error = to_error_model(value, fallback)
    return ErrorEnvelope(
        ok=False,
        error=ErrorEnvelopePayload(
            code=error.code,
            category=error.category,
            message=error.message,
            retryable=error.retryable,
            details=error.details,
            correlationId=error.correlation_id,
            causeCode=error.cause_code,
        ),
    )


def to_http_status(value: object, fallback: UnknownErrorInput | None = None) -> int:
    error = to_error_model(value, fallback)
    return error.http_status if error.http_status is not None else map_error_code_to_http_status(error.code)
