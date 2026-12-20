"""Onyx Client URL helper."""

import json
import logging
from typing import Any
from urllib.parse import quote

import aiohttp

from ..configuration.configuration import Configuration
from ..exception.invalid_stream_data import InvalidStreamDataException
from ..utils.const import (
    API_HEADERS,
    API_URL,
    REQUEST_CONNECT_TIMEOUT,
    REQUEST_TIMEOUT,
    STREAM_CONNECT_TIMEOUT,
    STREAM_MAX_LINE_BYTES,
    STREAM_READ_TIMEOUT,
)
from ..utils.response import check
from ..utils.sanitize import describe_exception, protect, strip_credentials

_LOGGER = protect(logging.getLogger(__name__))


def encode_path_segment(value: str) -> str:
    """URL-encode a single path segment and reject empty or dot segments.

    Raises ValueError if value is not a non-empty non-dot string.

    value: the raw path segment"""
    if not isinstance(value, str) or not value or value in (".", ".."):
        raise ValueError("INVALID_PATH_SEGMENT")
    return quote(value, safe="")


def _request_timeout() -> aiohttp.ClientTimeout:
    """Get the default HTTP timeout for non-streaming requests."""
    return aiohttp.ClientTimeout(
        total=REQUEST_TIMEOUT, sock_connect=REQUEST_CONNECT_TIMEOUT
    )


async def _decode_json(response: aiohttp.ClientResponse) -> Any | None:
    """Decode a JSON response body, logging and returning None on decode errors.

    response: the HTTP response to decode"""
    try:
        return await response.json()
    except (
        aiohttp.ContentTypeError,
        json.JSONDecodeError,
        UnicodeDecodeError,
        RecursionError,
    ) as ex:
        # pragma: no mutate start
        _LOGGER.error("received invalid JSON from ONYX API: %s", describe_exception(ex))
        # pragma: no mutate end
        return None


class UrlHelper:
    """URL helper for performing requests against the HELLA.ONYX API."""

    def __init__(self, config: Configuration, client_session: aiohttp.ClientSession):
        """Initialize the helper.

        config: the ONYX configuration
        client_session: the aiohttp client session to use"""
        self.config = config
        self.client_session = client_session
        self._stream_response = None

    @property
    def _headers(self) -> dict:
        """Get all common headers."""
        return {"Authorization": f"Bearer {self.config.access_token}", **API_HEADERS}

    def _base_url(self, with_api: bool = True) -> str:
        """Get the API base URL for this ONYX.CENTER.

        with_api: append the API version to the URL"""
        if self.config.is_local:
            api = f"https://{self.config.local_address}/api"
        else:
            api = f"{API_URL}/box/{encode_path_segment(self.config.fingerprint)}/api"
        if with_api:
            api = f"{api}/{self.config.api_version}"
        return api

    def _url(self, path: str = "", with_api: bool = True) -> str:
        """Get the request URL.

        path: the URL path
        with_api: append the API version to the URL"""
        return f"{self._base_url(with_api=with_api)}{path}"

    async def perform_get_request(self, path: str, with_api: bool = True) -> Any | None:
        """Perform a GET request.

        path: the URL path
        with_api: append the API version to the URL"""
        try:
            async with self.client_session.get(
                self._url(path, with_api=with_api),
                headers=self._headers,
                timeout=_request_timeout(),
                raise_for_status=False,
                ssl=not self.config.is_local,
            ) as response:
                if not check(response):
                    return None
                return await _decode_json(response)
        except aiohttp.ClientResponseError as ex:
            strip_credentials(ex)
            raise

    async def perform_delete_request(self, path: str) -> Any | None:
        """Perform a DELETE request.

        path: the URL path"""
        try:
            async with self.client_session.delete(
                self._url(path),
                headers=self._headers,
                timeout=_request_timeout(),
                raise_for_status=False,
                ssl=not self.config.is_local,
            ) as response:
                if not check(response):
                    return None
                return await _decode_json(response)
        except aiohttp.ClientResponseError as ex:
            strip_credentials(ex)
            raise

    async def perform_post_request(
        self,
        path: str,
        data: dict | None = None,
        timeout: aiohttp.ClientTimeout | None = None,
    ) -> Any | None:
        """Perform a POST request.

        path: the URL path
        data: the data to POST to the API (default: no body)
        timeout: the request timeout override (default: REQUEST_TIMEOUT)"""
        try:
            async with self.client_session.post(
                self._url(path),
                json=data,
                headers=self._headers,
                timeout=timeout or _request_timeout(),
                raise_for_status=False,
                ssl=not self.config.is_local,
            ) as response:
                if not check(response):
                    return None
                return await _decode_json(response)
        except aiohttp.ClientResponseError as ex:
            strip_credentials(ex)
            raise

    async def perform_status_request(self, method: str, path: str) -> int:
        """Perform a request and return only its HTTP status code.

        method: the HTTP method
        path: the URL path"""
        try:
            async with self.client_session.request(
                method,
                self._url(path),
                headers=self._headers,
                timeout=_request_timeout(),
                raise_for_status=False,
                ssl=not self.config.is_local,
            ) as response:
                return response.status
        except aiohttp.ClientResponseError as ex:
            strip_credentials(ex)
            raise

    async def start_stream(self, path: str):
        """Start a stream and yield its lines without line endings.

        Lines up to STREAM_MAX_LINE_BYTES are accepted (a snapshot is a single
        line); longer lines raise InvalidStreamDataException. Raises
        aiohttp.ClientResponseError on an erroneous HTTP response and
        aiohttp.ServerTimeoutError if no data arrives within the read timeout.

        path: the URL path"""
        try:
            async with self.client_session.get(
                self._url(path),
                headers=self._headers,
                timeout=aiohttp.ClientTimeout(
                    total=None,
                    sock_connect=STREAM_CONNECT_TIMEOUT,
                    sock_read=STREAM_READ_TIMEOUT,
                ),
                ssl=not self.config.is_local,
            ) as response:
                response.raise_for_status()
                self._stream_response = response
                buffer = bytearray()
                search_from = 0
                try:
                    async for chunk in response.content.iter_any():
                        buffer.extend(chunk)
                        while (newline := buffer.find(b"\n", search_from)) != -1:
                            if newline > STREAM_MAX_LINE_BYTES:
                                raise InvalidStreamDataException("STREAM_LINE_TOO_LONG")
                            line = bytes(buffer[:newline])
                            del buffer[: newline + 1]
                            search_from = 0
                            yield _decode(line)
                        if len(buffer) > STREAM_MAX_LINE_BYTES:
                            raise InvalidStreamDataException("STREAM_LINE_TOO_LONG")
                        search_from = len(buffer)
                    if buffer:
                        yield _decode(bytes(buffer))
                finally:
                    self._stream_response = None
        except aiohttp.ClientResponseError as ex:
            strip_credentials(ex)
            raise

    def close_stream(self):
        """Close the running stream, if any."""
        if self._stream_response is not None:
            self._stream_response.close()


def _decode(line: bytes) -> str:
    """Decode a stream line without its line ending.

    line: the raw line"""
    return line.decode("utf-8", errors="replace").rstrip("\r")
