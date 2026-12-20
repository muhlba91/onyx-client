"""Tests for the Onyx Client authorizer."""

from unittest.mock import AsyncMock, patch

import aiohttp
import pytest
from aioresponses import aioresponses

from onyx_client.authorizer import _api_url, authorize, exchange_code
from onyx_client.configuration.configuration import Configuration
from onyx_client.enum.verify_result import VerifyResult
from onyx_client.exception.invalid_configuration import InvalidConfigurationException
from onyx_client.utils.const import API_URL, REQUEST_CONNECT_TIMEOUT, REQUEST_TIMEOUT

DEFAULT_TIMEOUT = aiohttp.ClientTimeout(
    total=REQUEST_TIMEOUT, sock_connect=REQUEST_CONNECT_TIMEOUT
)


@patch("aiohttp.ClientSession")
@patch("onyx_client.authorizer.authorize")
@patch("onyx_client.client.OnyxClient.__init__", return_value=None)
@patch("onyx_client.client.OnyxClient.verify")
@pytest.mark.asyncio
async def test_exchange_code(mock_verify, mock_init, mock_authorize, mock_session):
    mock_conf = Configuration("finger", "token")
    mock_authorize.return_value = mock_conf
    mock_verify.return_value = VerifyResult.OK
    mock_session.close = AsyncMock()

    config = await exchange_code("code", mock_session, local_address="1.2.3.4")
    assert config == mock_conf
    mock_authorize.assert_called_once_with(
        "code", mock_session, local_address="1.2.3.4"
    )
    assert mock_verify.called
    assert mock_verify.call_count == 1
    mock_init.assert_called_once_with(mock_conf, mock_session)
    mock_session.close.assert_not_awaited()


@patch("onyx_client.authorizer.authorize")
@patch("onyx_client.client.OnyxClient.verify")
@pytest.mark.asyncio
async def test_exchange_code_creates_and_closes_session_if_none(
    mock_verify, mock_authorize
):
    mock_conf = Configuration("finger", "token")
    mock_authorize.return_value = mock_conf
    mock_verify.return_value = VerifyResult.OK

    with patch("aiohttp.ClientSession") as mock_cls:
        session_instance = mock_cls.return_value
        session_instance.close = AsyncMock()
        config = await exchange_code("code", None)
        assert config == mock_conf
        mock_authorize.assert_called_once_with(
            "code", session_instance, local_address=None
        )
        session_instance.close.assert_awaited_once()


@patch("onyx_client.authorizer.authorize")
@pytest.mark.asyncio
async def test_exchange_code_closes_owned_session_on_error(mock_authorize):
    mock_authorize.side_effect = aiohttp.ClientConnectionError("down")

    with patch("aiohttp.ClientSession") as mock_cls:
        session_instance = mock_cls.return_value
        session_instance.close = AsyncMock()
        with pytest.raises(aiohttp.ClientConnectionError):
            await exchange_code("code", None)
        session_instance.close.assert_awaited_once()


@patch("aiohttp.ClientSession")
@patch("onyx_client.authorizer.authorize")
@patch("onyx_client.client.OnyxClient.verify")
@pytest.mark.asyncio
async def test_exchange_code_failed(mock_verify, mock_authorize, mock_session):
    mock_verify.return_value = VerifyResult.UNAUTHORIZED
    config = await exchange_code("code", mock_session)
    assert config is None
    assert mock_authorize.called
    assert mock_verify.called


@pytest.mark.asyncio
async def test_authorize():
    session = aiohttp.ClientSession()
    with (
        patch.object(session, "post", wraps=session.post) as mock_post,
        aioresponses() as mock_response,
    ):
        mock_response.post(
            f"{API_URL}/authorize",
            status=200,
            payload={
                "fingerprint": "finger",
                "token": "token",
            },
        )
        config = await authorize("code", session)
        assert isinstance(config, Configuration)
        assert config.fingerprint == "finger"
        assert config.access_token == "token"
        assert config.local_address is None
        mock_post.assert_called_once_with(
            f"{API_URL}/authorize",
            json={"code": "code"},
            headers={"Content-Type": "application/json"},
            timeout=DEFAULT_TIMEOUT,
            raise_for_status=False,
            ssl=True,
        )
    await session.close()


@pytest.mark.asyncio
async def test_authorize_empty_local_address_uses_cloud_tls():
    session = aiohttp.ClientSession()
    with (
        patch.object(session, "post", wraps=session.post) as mock_post,
        aioresponses() as mock_response,
    ):
        mock_response.post(
            f"{API_URL}/authorize",
            status=200,
            payload={"fingerprint": "finger", "token": "token"},
        )
        config = await authorize("code", session, local_address="")
        assert isinstance(config, Configuration)
        assert config.local_address is None
        mock_post.assert_called_once_with(
            f"{API_URL}/authorize",
            json={"code": "code"},
            headers={"Content-Type": "application/json"},
            timeout=DEFAULT_TIMEOUT,
            raise_for_status=False,
            ssl=True,
        )
    await session.close()


@pytest.mark.asyncio
async def test_authorize_with_local_address():
    session = aiohttp.ClientSession()
    with (
        patch.object(session, "post", wraps=session.post) as mock_post,
        aioresponses() as mock_response,
    ):
        mock_response.post(
            "https://localhost/api/v3/authorize",
            status=200,
            payload={
                "fingerprint": "finger",
                "token": "token",
            },
        )
        config = await authorize("code", session, local_address="localhost")
        assert isinstance(config, Configuration)
        assert config.fingerprint == "finger"
        assert config.access_token == "token"
        assert config.local_address == "localhost"
        mock_post.assert_called_once_with(
            "https://localhost/api/v3/authorize",
            json={"code": "code"},
            headers={"Content-Type": "application/json"},
            timeout=DEFAULT_TIMEOUT,
            raise_for_status=False,
            ssl=False,
        )
    await session.close()


@pytest.mark.asyncio
async def test_authorize_invalid_local_address():
    session = aiohttp.ClientSession()
    try:
        with pytest.raises(InvalidConfigurationException):
            await authorize("code", session, local_address="192.168.1.1@evil.example")
    finally:
        await session.close()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("payload", "expected_log"),
    [
        (["not-a-dict"], "received invalid response"),
        ({}, "received invalid credentials"),
        ({"fingerprint": "finger"}, "received invalid credentials"),
        ({"fingerprint": "finger", "token": ""}, "received invalid credentials"),
        ({"token": "token"}, "received invalid credentials"),
        ({"fingerprint": "", "token": "token"}, "received invalid credentials"),
        ({"fingerprint": "..", "token": "token"}, "received invalid credentials"),
    ],
)
async def test_authorize_invalid_payload(payload, expected_log, caplog):
    session = aiohttp.ClientSession()
    with aioresponses() as mock_response:
        mock_response.post(f"{API_URL}/authorize", status=200, payload=payload)
        assert await authorize("code", session) is None
    await session.close()
    assert expected_log in caplog.text


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "kwargs",
    [
        {"body": "<html>error</html>", "content_type": "text/html"},
        {"body": "{", "content_type": "application/json"},
    ],
    ids=["html", "broken-json"],
)
async def test_authorize_non_json_response(kwargs, caplog):
    session = aiohttp.ClientSession()
    with aioresponses() as mock_response:
        mock_response.post(f"{API_URL}/authorize", status=200, **kwargs)
        assert await authorize("code", session) is None
    await session.close()
    assert "received invalid JSON" in caplog.text


@pytest.mark.asyncio
async def test_exchange_code_non_json_response(caplog):
    session = aiohttp.ClientSession()
    with aioresponses() as mock_response:
        mock_response.post(
            f"{API_URL}/authorize",
            status=200,
            body="<html>",
            content_type="text/html",
        )
        assert await exchange_code("code", client_session=session) is None
    await session.close()
    assert "received invalid JSON" in caplog.text


@pytest.mark.asyncio
@pytest.mark.parametrize("error", [aiohttp.ClientConnectionError("down"), TimeoutError])
async def test_authorize_propagates_network_errors(error):
    session = aiohttp.ClientSession()
    with aioresponses() as mock_response:
        mock_response.post(f"{API_URL}/authorize", exception=error)
        with pytest.raises((aiohttp.ClientConnectionError, TimeoutError)):
            await authorize("code", session)
    await session.close()


@pytest.mark.asyncio
async def test_authorize_error():
    session = aiohttp.ClientSession()
    with aioresponses() as mock_response:
        mock_response.post(f"{API_URL}/authorize", status=401)
        auth = await authorize("code", session)
        assert auth is None
    await session.close()


def test_api_url():
    assert _api_url() == API_URL


def test_api_url_with_local_address():
    assert _api_url("localhost") == "https://localhost/api/v3"
    assert _api_url("127.0.0.1") == "https://127.0.0.1/api/v3"
