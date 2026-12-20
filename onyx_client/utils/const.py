"""Constants for the Onyx Client."""

API_URL = "https://api.hella.link"
API_HEADERS = {
    "Content-Type": "application/json",
}
API_VERSION = "v6"
DEPRECATED_API_VERSION = "v3"
AUTHORIZE_API_VERSION = "v3"
STREAM_CONNECT_TIMEOUT = 10  # seconds
STREAM_READ_TIMEOUT = 90  # seconds, three missed pulses
STREAM_MAX_BACKOFF = 60  # seconds
CLOCK_TIMEOUT = 10  # seconds, the clock must not delay a stream reconnect
REQUEST_CONNECT_TIMEOUT = 10  # seconds
REQUEST_TIMEOUT = 30  # seconds
UPDATE_CHECK_TIMEOUT = 60  # seconds
STREAM_MAX_LINE_BYTES = 16 * 1024 * 1024
STREAM_MAX_EVENT_BYTES = 16 * 1024 * 1024
MERGE_PATCH_MAX_DEPTH = 64
