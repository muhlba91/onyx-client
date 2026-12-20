"""Onyx Client authorizer."""

import json
import logging

import aiohttp

from ..client import OnyxClient
from ..configuration.configuration import Configuration, normalize_local_address
from ..enum.verify_result import VerifyResult
from ..exception.invalid_configuration import InvalidConfigurationException
from ..utils.const import (
    API_HEADERS,
    API_URL,
    AUTHORIZE_API_VERSION,
    REQUEST_CONNECT_TIMEOUT,
    REQUEST_TIMEOUT,
)
from ..utils.response import check
from ..utils.sanitize import describe_exception, protect

_LOGGER = protect(logging.getLogger(__name__))


async def exchange_code(
    code: str,
    client_session: aiohttp.ClientSession | None = None,
    local_address: str | None = None,
) -> Configuration | None:
    """Exchange an API code for an access token and fingerprint.

    Raises InvalidConfigurationException on an invalid local_address.

    code: the access code
    client_session: the aiohttp client session to use
    local_address: local address to use for the request (default: None)"""
    normalized_address = normalize_local_address(local_address)
    own_session = client_session is None
    session = aiohttp.ClientSession() if own_session else client_session
    try:
        config = await authorize(code, session, local_address=normalized_address)
        if (
            config is not None
            and await OnyxClient(config, session).verify() == VerifyResult.OK
        ):
            return config
        return None
    finally:
        if own_session:
            await session.close()


async def authorize(
    code: str, client_session: aiohttp.ClientSession, local_address: str | None = None
) -> Configuration | None:
    """Authorize the client using an API code.

    Raises InvalidConfigurationException on an invalid local_address.

    code: the access code
    client_session: the aiohttp client session to use
    local_address: local address to use for the request (default: None)"""
    normalized_address = normalize_local_address(local_address)
    async with client_session.post(
        f"{_api_url(normalized_address)}/authorize",
        json={"code": code},
        headers=API_HEADERS,
        timeout=aiohttp.ClientTimeout(
            total=REQUEST_TIMEOUT, sock_connect=REQUEST_CONNECT_TIMEOUT
        ),
        raise_for_status=False,
        ssl=normalized_address is None,
    ) as response:
        if not check(response):
            # pragma: no mutate start
            _LOGGER.error("could not authorize client for ONYX API")
            # pragma: no mutate end
            return None
        try:
            data = await response.json()
        except (
            aiohttp.ContentTypeError,
            json.JSONDecodeError,
            UnicodeDecodeError,
            RecursionError,
        ) as ex:
            # pragma: no mutate start
            _LOGGER.error(
                "received invalid JSON from ONYX API: /authorize (%s)",
                describe_exception(ex),
            )
            # pragma: no mutate end
            return None
        if not isinstance(data, dict):
            # pragma: no mutate start
            _LOGGER.error("received invalid response from ONYX API: /authorize")
            # pragma: no mutate end
            return None
        try:
            return Configuration(
                data.get("fingerprint"),
                data.get("token"),
                local_address=normalized_address,
            )
        except InvalidConfigurationException:
            # pragma: no mutate start
            _LOGGER.error("received invalid credentials from ONYX API: /authorize")
            # pragma: no mutate end
            return None


def _api_url(local_address: str | None = None) -> str:
    """Get the base API URL.

    local_address: local address to use for the request (default: None)"""
    return (
        f"https://{local_address}/api/{AUTHORIZE_API_VERSION}"
        if local_address
        else API_URL
    )
