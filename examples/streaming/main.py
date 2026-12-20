"""Example streaming shutter positions from an ONYX.CENTER."""

import asyncio
import getopt
import os
from contextlib import aclosing
from sys import argv, exit

from onyx_client.client import OnyxClient, create
from onyx_client.device.device import Device
from onyx_client.device.shutter import Shutter
from onyx_client.enum.verify_result import VerifyResult
from onyx_client.stream.events import DeviceChanged, Pulse, Snapshot


def print_shutter(client: OnyxClient, device: Device) -> None:
    """Print the position of a shutter, taking its animation into account.

    client: the active ONYX client
    device: the device to inspect"""
    if isinstance(device, Shutter) and device.actual_position is not None:
        position = device.actual_position.effective_value(client.now())
        if position is not None:
            print(f"{device.name}: {position:.0f}%")


async def perform(
    fingerprint: str | None, access_token: str, local_address: str | None
) -> None:
    """Verify the connection and stream shutter positions until five pulses.

    fingerprint: the ONYX.CENTER fingerprint, or None for local access
    access_token: the permanent access token
    local_address: the local address, or None for the cloud API"""
    async with create(
        fingerprint=fingerprint, access_token=access_token, local_address=local_address
    ) as client:
        result = await client.verify()
        print(result)
        if result != VerifyResult.OK:
            return

        pulses = 0
        async with aclosing(client.stream()) as events:
            async for event in events:
                if isinstance(event, Snapshot):
                    for device in event.devices.values():
                        print_shutter(client, device)
                elif isinstance(event, DeviceChanged):
                    print_shutter(client, event.device)
                elif isinstance(event, Pulse):
                    pulses += 1
                    if pulses == 5:
                        break


if __name__ == "__main__":
    finger = os.environ.get("ONYX_FINGERPRINT") or None
    token = os.environ.get("ONYX_ACCESS_TOKEN", "")
    address = os.environ.get("ONYX_LOCAL_ADDRESS") or None
    opts, _ = getopt.getopt(argv[1:], "hf:a:", ["fingerprint=", "address="])
    for opt, arg in opts:
        if opt in ("-f", "--fingerprint"):
            finger = arg or None
        elif opt in ("-a", "--address"):
            address = arg or None

    if (not finger and not address) or not token:
        print(
            "Provide ONYX_ACCESS_TOKEN and either ONYX_FINGERPRINT (-f) or ONYX_LOCAL_ADDRESS (-a)."
        )
        exit(1)

    asyncio.run(perform(finger, token, address))
