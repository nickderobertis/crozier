

import typing

from .ha_devices_device import HaDevicesDevice
from .ha_devices_folder import HaDevicesFolder
from .ha_devices_snippet import HaDevicesSnippet

HaDevices = typing.Union[HaDevicesFolder, HaDevicesSnippet, HaDevicesDevice]
