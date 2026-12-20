"""Tests for the Configuration class."""

import pytest

from onyx_client.configuration.configuration import (
    Configuration,
    normalize_local_address,
)
from onyx_client.exception.invalid_configuration import InvalidConfigurationException


class TestConfiguration:
    def test_init(self):
        config = Configuration("finger", "token")
        assert config.fingerprint == "finger"
        assert config.access_token == "token"
        assert config.local_address is None
        assert config.api_version == "v6"

    def test_init_deprecated_api_version(self):
        config = Configuration("finger", "token", api_version="v3")
        assert config.api_version == "v3"

    def test_init_unsupported_api_version(self):
        with pytest.raises(InvalidConfigurationException):
            Configuration("finger", "token", api_version="v5")

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("localhost", "localhost"),
            (" 192.168.1.1 ", "192.168.1.1"),
            ("192.168.1.1:8443", "192.168.1.1:8443"),
            ("[::1]:8443", "[::1]:8443"),
        ],
    )
    def test_init_local_address(self, raw, expected):
        config = Configuration("finger", "token", local_address=raw)
        assert config.fingerprint == "finger"
        assert config.access_token == "token"
        assert config.local_address == expected
        assert config.is_local

    @pytest.mark.parametrize("raw", [None, "", "   "])
    def test_init_empty_local_address_uses_cloud(self, raw):
        config = Configuration("finger", "token", local_address=raw)
        assert config.local_address is None
        assert not config.is_local

    @pytest.mark.parametrize(
        "address",
        [
            "192.168.1.1@evil.example",
            "https://192.168.1.1",
            "192.168.1.1/path",
            "192.168.1.1?a=1",
            "192.168.1.1#frag",
            "192.168.1.1:99999",
            "192.168.1.1:0",
            "localhost:",
            "[::1]:",
            "evil.example\\foo",
            "host name",
            "host\nname",
            "host\x7fname",
            "host\x85name",
            "host\u200bname",
            123,
        ],
    )
    def test_init_invalid_local_address(self, address):
        with pytest.raises(InvalidConfigurationException):
            Configuration("finger", "token", local_address=address)

    @pytest.mark.parametrize(
        "token", [None, "", "   ", "bad token", "bad\ntoken", "bad\x7ftoken", 123]
    )
    def test_init_invalid_access_token(self, token):
        with pytest.raises(InvalidConfigurationException):
            Configuration("finger", token)

    @pytest.mark.parametrize("fingerprint", [None, "", "   ", ".", "..", " .. ", 123])
    def test_init_invalid_fingerprint_cloud(self, fingerprint):
        with pytest.raises(InvalidConfigurationException):
            Configuration(fingerprint, "token")

    def test_init_local_without_fingerprint(self):
        config = Configuration(None, "token", local_address="192.168.1.1")
        assert config.fingerprint is None
        assert config.identifier == "192.168.1.1"

    def test_normalize_local_address_none(self):
        assert normalize_local_address(None) is None

    def test_identifier_fingerprint(self):
        config = Configuration("finger", "token")
        assert config.identifier == "finger"

    def test_identifier_local_address(self):
        config = Configuration("finger", "token", local_address="localhost")
        assert config.identifier == "localhost"

    def test_is_not_local(self):
        config = Configuration("finger", "token")
        assert not config.is_local

    def test_is_local(self):
        config = Configuration("finger", "token", local_address="localhost")
        assert config.is_local

    def test_repr_masks_token(self):
        config = Configuration("finger", "s3cr3t", local_address="1.2.3.4")
        assert "s3cr3t" not in repr(config)
        assert "s3cr3t" not in str(config)
        assert repr(config) == (
            "Configuration(fingerprint='finger', access_token='***', "
            "local_address='1.2.3.4', api_version='v6')"
        )

    def test_repr_without_token(self):
        config = Configuration("finger", "token")
        config.access_token = None
        assert "access_token=None" in repr(config)
