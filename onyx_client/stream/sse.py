"""Server-Sent Events parser."""

from collections.abc import AsyncIterable, AsyncIterator

from ..exception.invalid_stream_data import InvalidStreamDataException
from ..utils.const import STREAM_MAX_EVENT_BYTES


async def parse(lines: AsyncIterable[str]) -> AsyncIterator[tuple[str, str]]:
    """Parse Server-Sent Events from lines without line endings.

    Yields (event, data) whenever a blank line completes an event with data.
    Multi-line data is joined with newlines; comments and unknown fields are
    ignored. Events exceeding STREAM_MAX_EVENT_BYTES raise
    InvalidStreamDataException.

    lines: the lines of the stream"""
    event, data, size = "message", [], 0
    async for line in lines:
        if not line:
            if data:
                yield event, "\n".join(data)
            event, data, size = "message", [], 0
            continue
        field, _, value = line.partition(":")
        value = value.removeprefix(" ")
        if field == "event":
            event = value or "message"
        elif field == "data":
            size += len(value.encode("utf-8")) + (1 if data else 0)
            if size > STREAM_MAX_EVENT_BYTES:
                raise InvalidStreamDataException("STREAM_EVENT_TOO_LARGE")
            data.append(value)
