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

    def test_init_strips_credentials(self):
        config = Configuration("  finger\t", "\n token  ")
        assert config.fingerprint == "finger"
        assert config.access_token == "token"

    def test_init_deprecated_api_version(self):
        config = Configuration("finger", "token", api_version="v3")
        assert config.api_version == "v3"

    def test_init_unsupported_api_version(self):
        with pytest.raises(
            InvalidConfigurationException, match="UNSUPPORTED_API_VERSION"
        ):
            Configuration("finger", "token", api_version="v5")

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("localhost", "localhost"),
            ("my_host", "my_host"),
            ("onyx_center.local", "onyx_center.local"),
            (" 192.168.1.1 ", "192.168.1.1"),
            ("192.168.1.1:8443", "192.168.1.1:8443"),
            ("onyx.local.", "onyx.local."),
            ("m\u00fcnchen.de", "m\u00fcnchen.de"),
            ("b\u00fcro.local:8443", "b\u00fcro.local:8443"),
            ("[::1]", "[::1]"),
            ("[::1]:8443", "[::1]:8443"),
            ("[2001:db8::1]", "[2001:db8::1]"),
            ("a." * 126 + "a", "a." * 126 + "a"),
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
            "[not-ipv6]",
            "[:::]",
            "[127.0.0.1]",
            "[::1%eth0]",
            "evil.example\\foo",
            "a{b}",
            "*",
            "a%b",
            "a,b",
            "-bad.local",
            "bad-.local",
            "a..b",
            ".",
            "a." * 126 + "aa",
            "host name",
            "host\nname",
            "host\x00name",
            "host\x7fname",
            "host\x85name",
            "host\u200bname",
            123,
        ],
    )
    def test_init_invalid_local_address(self, address):
        with pytest.raises(
            InvalidConfigurationException, match="INVALID_LOCAL_ADDRESS"
        ):
            Configuration("finger", "token", local_address=address)

    @pytest.mark.parametrize(
        "token",
        [
            None,
            "",
            "   ",
            "bad token",
            "bad\ntoken",
            "bad\x00token",
            "bad\x7ftoken",
            "bad\u200btoken",
            123,
        ],
    )
    def test_init_invalid_access_token(self, token):
        with pytest.raises(InvalidConfigurationException, match="INVALID_ACCESS_TOKEN"):
            Configuration("finger", token)

    @pytest.mark.parametrize(
        "fingerprint",
        [
            None,
            "",
            "   ",
            ".",
            "..",
            " .. ",
            "bad fp",
            "bad\x00fp",
            "bad\u200bfp",
            123,
        ],
    )
    def test_init_invalid_fingerprint_cloud(self, fingerprint):
        with pytest.raises(InvalidConfigurationException, match="INVALID_FINGERPRINT"):
            Configuration(fingerprint, "token")

    @pytest.mark.parametrize("fingerprint", [None, "", "   "])
    def test_init_local_without_fingerprint(self, fingerprint):
        config = Configuration(fingerprint, "token", local_address="192.168.1.1")
        assert config.fingerprint is None
        assert config.identifier == "192.168.1.1"

    def test_init_local_strips_fingerprint(self):
        config = Configuration(" finger ", " token ", local_address="192.168.1.1")
        assert config.fingerprint == "finger"
        assert config.access_token == "token"

    @pytest.mark.parametrize("fingerprint", [".", "..", "bad fp", "bad\x00fp", 123])
    def test_init_invalid_fingerprint_local(self, fingerprint):
        with pytest.raises(InvalidConfigurationException, match="INVALID_FINGERPRINT"):
            Configuration(fingerprint, "token", local_address="192.168.1.1")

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
