"""Onyx Client response utils."""

import logging

import aiohttp

from .sanitize import protect

_LOGGER = protect(logging.getLogger(__name__))


def check(response: aiohttp.ClientResponse) -> bool:
    """Check the response for a success HTTP status code.

    Success codes are:
      - 200

    response: the response to check"""
    if response.status == 200:
        # pragma: no mutate start
        _LOGGER.debug("received HTTP response from ONYX API: %s", response.status)
        # pragma: no mutate end
        return True
    # pragma: no mutate start
    _LOGGER.error("received erroneous HTTP response from ONYX API: %s", response.status)
    # pragma: no mutate end
    return False
