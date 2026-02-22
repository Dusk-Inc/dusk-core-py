import inspect
from collections.abc import AsyncIterable
from typing import Any


def is_promise_like(value: Any) -> bool:
    if value is None:
        return False
    then = getattr(value, "then", None)
    return callable(then)


def is_async_iterable(value: Any) -> bool:
    return isinstance(value, AsyncIterable)


async def read_stream_to_buffer(stream: Any) -> bytes:
    if stream is None:
        return b""

    if hasattr(stream, "read") and callable(stream.read):
        data = stream.read()
        if inspect.isawaitable(data):
            data = await data
        if data is None:
            return b""
        if isinstance(data, str):
            return data.encode("utf-8")
        return bytes(data)

    chunks: list[bytes] = []
    if hasattr(stream, "__aiter__"):
        async for chunk in stream:
            if isinstance(chunk, str):
                chunks.append(chunk.encode("utf-8"))
            else:
                chunks.append(bytes(chunk))
        return b"".join(chunks)

    if hasattr(stream, "__iter__"):
        for chunk in stream:
            if isinstance(chunk, str):
                chunks.append(chunk.encode("utf-8"))
            else:
                chunks.append(bytes(chunk))
        return b"".join(chunks)

    raise TypeError("Stream must be readable or iterable.")
