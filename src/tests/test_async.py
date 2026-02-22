import unittest

from functions.asyncs import is_async_iterable, is_promise_like, read_stream_to_buffer


class _Thenable:
    def then(self) -> None:
        return None


class _AsyncRange:
    def __init__(self) -> None:
        self._values = ["hello", " ", "world"]

    def __aiter__(self):
        self._iter = iter(self._values)
        return self

    async def __anext__(self):
        try:
            return next(self._iter)
        except StopIteration as error:
            raise StopAsyncIteration from error


class TestAsync(unittest.IsolatedAsyncioTestCase):
    async def test_domain__read_stream_to_buffer__joins_data(self) -> None:
        result = await read_stream_to_buffer(["hello", " ", "world"])
        self.assertEqual(result, b"hello world")

    async def test_boundary__read_stream_to_buffer__none_returns_empty(self) -> None:
        result = await read_stream_to_buffer(None)
        self.assertEqual(result, b"")

    async def test_domain__read_stream_to_buffer__async_iterable(self) -> None:
        result = await read_stream_to_buffer(_AsyncRange())
        self.assertEqual(result, b"hello world")

    def test_domain__is_promise_like__returns_true_for_thenable(self) -> None:
        self.assertTrue(is_promise_like(_Thenable()))

    def test_complement__is_promise_like__plain_object_false(self) -> None:
        self.assertFalse(is_promise_like({"ok": True}))

    def test_domain__is_async_iterable__returns_true(self) -> None:
        self.assertTrue(is_async_iterable(_AsyncRange()))

    def test_complement__is_async_iterable__sync_array_false(self) -> None:
        self.assertFalse(is_async_iterable(["value"]))
