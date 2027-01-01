

import typing

from .vpn_settings_device import VpnSettingsDevice
from .vpn_settings_folder import VpnSettingsFolder
from .vpn_settings_snippet import VpnSettingsSnippet

VpnSettings = typing.Union[VpnSettingsFolder, VpnSettingsSnippet, VpnSettingsDevice]
