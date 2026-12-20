# Onyx Client

[![License](https://img.shields.io/github/license/muhlba91/onyx-client?style=for-the-badge)](LICENSE)
[![Release workflow status](https://img.shields.io/github/actions/workflow/status/muhlba91/onyx-client/release.yml?style=for-the-badge)](https://github.com/muhlba91/onyx-client/actions/workflows/release.yml)
[![Coverage](https://img.shields.io/coveralls/github/muhlba91/onyx-client?style=for-the-badge)](https://coveralls.io/github/muhlba91/onyx-client)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/muhlba91/onyx-client/badge?style=for-the-badge)](https://scorecard.dev/viewer/?uri=github.com/muhlba91/onyx-client)
[![Supported Python versions](https://img.shields.io/pypi/pyversions/onyx-client?style=for-the-badge)](https://pypi.org/project/onyx-client/)
[![PyPI version](https://img.shields.io/pypi/v/onyx-client?style=for-the-badge)](https://pypi.org/project/onyx-client/)
[![Release date](https://img.shields.io/github/release-date/muhlba91/onyx-client?style=for-the-badge)](https://github.com/muhlba91/onyx-client/releases)
[![PyPI downloads](https://img.shields.io/pypi/dm/onyx-client?style=for-the-badge)](https://pypi.org/project/onyx-client/)
[![Contributors](https://img.shields.io/github/all-contributors/muhlba91/onyx-client?color=ee8449&style=for-the-badge)](#contributors)
<a href="https://www.buymeacoffee.com/muhlba91" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="28" width="150"></a>

This repository contains a Python HTTP client for [Hella](https://www.hella.info)'s [ONYX.CENTER API](https://github.com/hella-info/onyx_api).

---

## API Versions

Update Hella devices to the latest firmware to use the current API.

| Hella API Version | Client Version                           |
|-------------------|------------------------------------------|
| v6                | >= 12.0.0                                |
| v3                | >= 3.1.0 (deprecated, removed in 14.0.0) |
| v2                | >= 2.5.0 < 3.0.0                         |

The client uses `v6` by default. `api_version="v3"` is still accepted for ONYX.CENTERs that do not support v6; v6-only features (automations, update status, logout, tint, active command) are unavailable then and their calls fail.

## Installation

Python 3.14 (`>=3.14,<3.15`) is required. The package is published on [PyPI](https://pypi.org/project/onyx-client/):

```bash
pip install onyx-client
```

## Configuration

`onyx_client.configuration.configuration.Configuration` holds the connection properties. `onyx_client.client.create` accepts either a `Configuration` object (`config`) or the corresponding keyword arguments plus `client_session`.

**Attention**: Read the [Onyx API Access Control](https://github.com/hella-info/onyx_api#access-control) documentation to retrieve the fingerprint and access token.

| Option           | Description                                                                     |
|------------------|---------------------------------------------------------------------------------|
| `config`         | A pre-built `Configuration` object (`create()` only, default: `None`)           |
| `fingerprint`    | The fingerprint of the ONYX.CENTER (required for cloud access)                  |
| `access_token`   | The permanent access token (required)                                           |
| `local_address`  | The local host or `host:port` to use (default: `None`)                          |
| `api_version`    | The API version to use (default: `v6`, deprecated: `v3`)                        |
| `client_session` | An existing `aiohttp.ClientSession` (`create()` only, default: `None`, new one) |

Invalid values for `api_version`, `local_address`, `access_token` or `fingerprint` (in cloud mode) raise `InvalidConfigurationException`.

### Local Access

Setting `local_address` routes all API requests directly to `https://<local_address>/api/...` on the local network. Local connections disable TLS certificate verification (`ssl=False`) because the ONYX.CENTER uses a self-signed certificate.

### Logging

The client logs to the `onyx_client.*` loggers. Log messages and `Resynced.reason` never contain the access token; the fingerprint (or local address) identifies the ONYX.CENTER. `repr(Configuration)` masks the access token.

### Access Control Helper

The async function `onyx_client.authorizer.exchange_code(code, client_session=None, local_address=None)` exchanges an API code for a verified `Configuration`, or returns `None` if authorization or verification fails. Pass `local_address` and `client_session` as keyword arguments.

## Usage

### Initialization

Instantiate the client with `onyx_client.client.create`. When `client_session` is omitted, `await client.close()` (or exiting `async with create(...)`) closes the session created by the client. Caller-supplied sessions are owned and closed by the caller.

```python
import aiohttp

from onyx_client.authorizer import exchange_code
from onyx_client.client import create


async def example() -> None:
    # managed session created by the client
    async with create(fingerprint="fingerprint", access_token="access_token") as client:
        await client.verify()

    # local API access
    async with create(
        fingerprint="fingerprint",
        access_token="access_token",
        local_address="192.168.1.10",
    ) as client:
        await client.verify()

    # shared aiohttp session with code exchange
    async with aiohttp.ClientSession() as client_session:
        config = await exchange_code("code", client_session=client_session)
        if config is not None:
            async with create(config=config, client_session=client_session) as client:
                await client.verify()
```

### Verification

`verify()` checks the connection and returns a `VerifyResult`:

- `OK`: connection and credentials succeeded
- `UNREACHABLE`: the ONYX.CENTER could not be reached or sent an unexpected response
- `UNAUTHORIZED`: HTTP 401 or 403
- `VERSION_UNSUPPORTED`: the ONYX.CENTER does not offer the configured API version

### Devices and Groups

- `devices()` and `device(identifier)` read device summaries and full device details.
- `send_command(identifier, command)` and `cancel_command(identifier)` send or cancel a `DeviceCommand` (with either an `Action` or a `properties` dict; supplying neither or both raises `InvalidCommandException`).
- `groups()`, `group(identifier)`, `send_group_command(identifier, command)` and `cancel_group_command(identifier)` read and control device groups.

```python
from onyx_client.data.device_command import DeviceCommand
from onyx_client.enum.action import Action

await client.send_command("device-id", DeviceCommand(action=Action.STOP))
await client.send_command(
    "device-id", DeviceCommand(properties={"target_position": 50})
)
```

### Streaming

`stream()` yields the state of the ONYX.CENTER as events while iterated. The client never runs background tasks.

```python
from contextlib import aclosing

from onyx_client.stream.events import DeviceChanged, Snapshot

async with aclosing(client.stream()) as events:
    async for event in events:
        if isinstance(event, Snapshot):
            print(event.devices)
        elif isinstance(event, DeviceChanged):
            print(event.device)
```

| Event                | Emitted when                                                                                                                                      |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| `Snapshot`           | the stream (re)connects; carries all `devices`, `groups`, `automations` and the `update` status                                                   |
| `DeviceAdded`        | a device was added; carries the complete `device`                                                                                                 |
| `DeviceChanged`      | a device changed; carries the complete `device`                                                                                                   |
| `DeviceRemoved`      | a device was removed; carries its `identifier`                                                                                                    |
| `GroupsChanged`      | any group changed; carries all `groups`                                                                                                           |
| `AutomationsChanged` | any automation changed; carries all `automations`                                                                                                 |
| `UpdateChanged`      | the update status changed; carries the `update` status                                                                                            |
| `Pulse`              | the ONYX.CENTER sends its heartbeat (every 30 seconds on current firmware); carries its `time`                                                    |
| `Resynced`           | the stream reconnected; carries the `reason` (error class, HTTP status and path, never credentials) before the replacing `Snapshot` and differences |

The client applies the patches of the stream to its own copy of the state, so every event carries complete objects. On errors, or if no data arrives for 90 seconds, it reconnects with an exponential backoff (1 to 60 seconds). Before every (re)connect the clock offset is measured; if the ONYX.CENTER's clock does not answer within 10 seconds or sends invalid data, the previous offset is kept and the connect continues. Rejected credentials (HTTP 401/403) raise `aiohttp.ClientResponseError` without request headers, so the error never carries the access token. `resync()` forces a reconnect, e.g. to periodically replace the state with a fresh snapshot; calling `resync()` during a patch batch drops the remaining change events and the reconnect does not repeat them, so only the new `Snapshot` carries that state. `await client.close()` ends the stream immediately during backoff or at the next message or reconnect; break out of the loop inside `contextlib.aclosing(client.stream())` to release the connection immediately.

### Animations

ONYX reports movements as animations and keeps reporting the value from before a movement, even after it finished. Use `effective_value(client.now())` to get the current value of animated properties (e.g. `actual_position`, `actual_angle`, `actual_brightness`); `is_animating(client.now())` tells whether the property is still animated. `client.now()` is the ONYX.CENTER time, corrected by the clock offset measured on every (re)connect.

### Automations, Updates and Logout

- `automations()`, `enable_automation(identifier)` and `disable_automation(identifier)` read and switch the automations.
- `update_status()`, `check_for_update()` and `install_update()` read and install software updates of the ONYX.CENTER. Installing restarts the ONYX.CENTER; the stream reconnects once it is back.
- `logout()` revokes the access token and returns `True` if the token is invalid afterwards.

### Examples

The [`examples/streaming/main.py`](examples/streaming/main.py) script verifies the connection and streams shutter positions using `ONYX_ACCESS_TOKEN`, `ONYX_FINGERPRINT` and `ONYX_LOCAL_ADDRESS`.

## Migration from 12.x to 13.0.0

- `Configuration` and `create()` validate `local_address`, `access_token` and `fingerprint` and raise `InvalidConfigurationException` on invalid values; `authorize()` and `exchange_code()` raise `InvalidConfigurationException` on an invalid `local_address` (invalid credentials from the server are logged and return `None`). Surrounding whitespace is stripped from `local_address`, `access_token` and `fingerprint`; an empty `local_address` selects the cloud API with TLS enabled.
- Path-taking methods (`device`, `send_command`, `cancel_command`, `group`, `send_group_command`, `cancel_group_command`, `enable_automation`, `disable_automation`) reject empty or `.`/`..` identifiers with `ValueError`.
- Model equality (`__eq__`) compares only objects of the same concrete type: objects of different types, including a subclass and its base class, now compare unequal.
- REST methods and `authorize()` pass `raise_for_status=False`, so a caller-supplied `aiohttp.ClientSession(raise_for_status=True)` no longer raises `ClientResponseError` on non-200 responses; calls return `None`, `False` or a `VerifyResult` instead.
- Malformed or non-JSON responses (including invalid JSON shapes) from REST methods and `authorize()` log an error without credentials and return `None` or `False` instead of raising decode or type errors. Connection errors and timeouts still raise; `verify()` still returns `VerifyResult.UNREACHABLE`.
- REST and authorization requests enforce default HTTP timeouts (30 s; 60 s for `check_for_update()`), and SSE lines and events enforce a 16 MiB cap (`InvalidStreamDataException`).

## Migration from 11.x to 12.0.0

- The client uses API `v6`; pass `api_version="v3"` to keep using v3 (deprecated, removed in 14.0.0).
- `events()`, `start()`, `stop()`, `set_event_callback()` and the `event_loop` parameters are removed; use `stream()`.
- `Configuration` raises `InvalidConfigurationException` for an unsupported `api_version`.
- `verify()` returns a `VerifyResult` instead of a boolean.
- `devices()` has no `include_details` parameter anymore and returns summaries; use `device(identifier)` for the properties.
- Devices are immutable by convention: `update_with()` and `keys()` are removed; every event carries the complete device.
- The device type is taken from the API's type only. Unknown types are `DeviceType.UNKNOWN`; `raw_type` keeps the API value.
- `NumericValue.read_only` is renamed to `readonly`. `BooleanValue` is removed; enumerations are `EnumValue`s.
- `AnimationKeyframe` takes `(value, duration, delay, interpolation)`.
- `Click` and `Switch` take the same leading arguments as all other devices; all devices accept `raw_type`, `tint` and `active_command` as keyword arguments.
- `init_device(identifier, data)` takes the complete API data; `numeric_value()`, `boolean_value()`, `onyx_client.utils.device_type`, `onyx_client.utils.filter` and `UpdateException` are removed.

---

## Development

Tool versions (Python, uv, [Poetry](https://python-poetry.org/), actionlint, rumdl) are managed with [mise](https://mise.jdx.dev): run `mise trust` and `mise install` once, then install dependencies with Poetry:

```bash
poetry install
```

### Testing

Run the test suite (enforces 95% coverage):

```bash
poetry run pytest
```

Run mutation testing with mutmut:

```bash
poetry run mutmut run
poetry run mutmut results
```

### Linting and Code Style

Install the `pre-commit` and `commit-msg` hooks:

```bash
poetry run pre-commit install
```

Run all lint and format checks (or `mise run lint`):

```bash
poetry check
poetry run ruff check .
poetry run ruff format --check .
actionlint
rumdl check --exclude CHANGELOG.md .
```

### Building

The package version in [`pyproject.toml`](pyproject.toml) is managed by release-please. Build the distribution into `dist/` with Poetry:

```bash
poetry build
```

### Commit Message

This project follows [Conventional Commits](https://www.conventionalcommits.org/) and the rules in [`.conform.yaml`](.conform.yaml).

---

## Contributors

Thanks goes to these wonderful people ([emoji key](https://allcontributors.org/docs/en/emoji-key)):

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="https://muehlbachler.io/"><img src="https://avatars.githubusercontent.com/u/653739?v=4?s=100" width="100px;" alt="Daniel Mühlbachler-Pietrzykowski"/><br /><sub><b>Daniel Mühlbachler-Pietrzykowski</b></sub></a><br /><a href="#maintenance-muhlba91" title="Maintenance">🚧</a> <a href="https://github.com/muhlba91/onyx-client/commits?author=muhlba91" title="Code">💻</a> <a href="https://github.com/muhlba91/onyx-client/commits?author=muhlba91" title="Documentation">📖</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/MitterdorferMathias"><img src="https://avatars.githubusercontent.com/u/32190212?v=4?s=100" width="100px;" alt="Mathias Mitterdorfer"/><br /><sub><b>Mathias Mitterdorfer</b></sub></a><br /><a href="https://github.com/muhlba91/onyx-client/commits?author=MitterdorferMathias" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/robertweitl"><img src="https://avatars.githubusercontent.com/u/121123263?v=4?s=100" width="100px;" alt="Robert Weitlaner"/><br /><sub><b>Robert Weitlaner</b></sub></a><br /><a href="https://github.com/muhlba91/onyx-client/commits?author=robertweitl" title="Code">💻</a></td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->

This project follows the [all-contributors](https://github.com/all-contributors/all-contributors) specification.

To add a contributor (requires a local Node installation):

```bash
npx all-contributors-cli add <username> <contribution-types>
```

## Supporting

If you use this library and want to support my efforts, you can buy me a coffee.

<a href="https://www.buymeacoffee.com/muhlba91" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="75" width="300"></a>
