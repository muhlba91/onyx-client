"""Tests for the Server-Sent Events parser."""

from unittest.mock import patch

import pytest

from onyx_client.exception.invalid_stream_data import InvalidStreamDataException
from onyx_client.stream.sse import parse


async def lines(*values: str):
    for value in values:
        yield value


async def events(*values: str) -> list:
    return [event async for event in parse(lines(*values))]


@pytest.mark.asyncio
async def test_parse():
    assert await events(
        "event: pulse", "data: 1", "", "event: patch", "data: {}", ""
    ) == [
        ("pulse", "1"),
        ("patch", "{}"),
    ]


@pytest.mark.asyncio
async def test_parse_multi_line_data():
    assert await events("event: snapshot", "data: {", "data:}", "") == [
        ("snapshot", "{\n}")
    ]


@pytest.mark.asyncio
async def test_parse_default_event():
    assert await events("data: 1", "") == [("message", "1")]


@pytest.mark.asyncio
async def test_parse_ignores_comments_and_unknown_fields():
    assert await events(": comment", "id: 1", "retry: 10", "data: 1", "") == [
        ("message", "1")
    ]


@pytest.mark.asyncio
async def test_parse_ignores_events_without_data():
    assert await events("event: patch", "", "data: 1", "") == [("message", "1")]


@pytest.mark.asyncio
async def test_parse_ignores_incomplete_event():
    assert await events("event: patch", "data: 1") == []


@pytest.mark.asyncio
async def test_parse_keeps_further_spaces():
    assert await events("data:  1", "") == [("message", " 1")]


@pytest.mark.asyncio
async def test_parse_empty_event_name():
    assert await events("event:", "data: 1", "") == [("message", "1")]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "chunk",
    [
        ("data: 123", "data: 45", ""),
        ("data: \U0001f600\U0001f600", ""),
    ],
)
async def test_parse_exceeds_max_event_bytes(chunk):
    with (
        patch("onyx_client.stream.sse.STREAM_MAX_EVENT_BYTES", 5),
        pytest.raises(InvalidStreamDataException, match="STREAM_EVENT_TOO_LARGE"),
    ):
        await events(*chunk)


@pytest.mark.asyncio
async def test_parse_exact_max_event_bytes():
    with patch("onyx_client.stream.sse.STREAM_MAX_EVENT_BYTES", 5):
        assert await events("data: 12", "data: 34", "") == [("message", "12\n34")]
