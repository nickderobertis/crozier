

import typing

from .tcp_settings_device import TcpSettingsDevice
from .tcp_settings_folder import TcpSettingsFolder
from .tcp_settings_snippet import TcpSettingsSnippet

TcpSettings = typing.Union[TcpSettingsFolder, TcpSettingsSnippet, TcpSettingsDevice]
