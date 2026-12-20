"""Onyx Client API configuration."""

import unicodedata
from urllib.parse import urlsplit

from ..exception.invalid_configuration import InvalidConfigurationException
from ..utils.const import API_VERSION, DEPRECATED_API_VERSION
from ..utils.sanitize import MASK


def _has_disallowed_chars(value: str) -> bool:
    """Return True if value contains whitespace or control/format characters.

    value: the string to inspect"""
    return any(ch.isspace() or unicodedata.category(ch) in ("Cc", "Cf") for ch in value)


def normalize_local_address(local_address: str | None) -> str | None:
    """Normalize and validate an optional local ONYX.CENTER host or host:port.

    Empty or whitespace-only strings normalize to None so the cloud API with TLS
    verification is used. Raises InvalidConfigurationException on invalid input.

    local_address: the local host or host:port, or None"""
    if local_address is None:
        return None
    if not isinstance(local_address, str):
        raise InvalidConfigurationException("INVALID_LOCAL_ADDRESS")
    address = local_address.strip()
    if not address:
        return None
    if _has_disallowed_chars(address) or "\\" in address or address.endswith(":"):
        raise InvalidConfigurationException("INVALID_LOCAL_ADDRESS")
    try:
        parsed = urlsplit(f"https://{address}")
        port = parsed.port
        if parsed.hostname:
            parsed.hostname.encode("idna")
    except (ValueError, UnicodeError) as ex:
        raise InvalidConfigurationException("INVALID_LOCAL_ADDRESS") from ex
    if (
        not parsed.hostname
        or port == 0
        or parsed.username is not None
        or parsed.password is not None
        or parsed.path
        or parsed.query
        or parsed.fragment
        or parsed.netloc != address
    ):
        raise InvalidConfigurationException("INVALID_LOCAL_ADDRESS")
    return address


class Configuration:
    """The API connection configuration. Its repr masks the access token."""

    def __init__(
        self,
        fingerprint: str | None,
        access_token: str,
        local_address: str | None = None,
        api_version: str = API_VERSION,
    ):
        """Initialize the configuration.

        Raises InvalidConfigurationException on invalid parameters.

        fingerprint: the ONYX.CENTER device fingerprint
        access_token: the access token to use
        local_address: the local address to use (default: None)
        api_version: the API version to use (default: v6, deprecated: v3)"""
        if api_version not in (API_VERSION, DEPRECATED_API_VERSION):
            raise InvalidConfigurationException("UNSUPPORTED_API_VERSION")

        normalized_address = normalize_local_address(local_address)
        if (
            not isinstance(access_token, str)
            or not access_token
            or _has_disallowed_chars(access_token)
        ):
            raise InvalidConfigurationException("INVALID_ACCESS_TOKEN")
        if normalized_address is None and (
            not isinstance(fingerprint, str)
            or not fingerprint.strip()
            or fingerprint.strip() in (".", "..")
        ):
            raise InvalidConfigurationException("INVALID_FINGERPRINT")

        self.fingerprint = fingerprint
        self.access_token = access_token
        self.local_address = normalized_address
        self.api_version = api_version

    @property
    def identifier(self) -> str:
        """Get the identifier for this configuration."""
        return self.local_address if self.is_local else self.fingerprint

    @property
    def is_local(self) -> bool:
        """Return True if the configuration is set to use a local address."""
        return self.local_address is not None

    def __repr__(self) -> str:
        """Describe the configuration without the access token."""
        token = MASK if self.access_token else None
        return (
            f"Configuration(fingerprint={self.fingerprint!r}, "
            f"access_token={token!r}, local_address={self.local_address!r}, "
            f"api_version={self.api_version!r})"
        )
