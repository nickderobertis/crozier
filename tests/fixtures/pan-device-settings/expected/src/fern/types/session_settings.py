

import typing

from .session_settings_device import SessionSettingsDevice
from .session_settings_folder import SessionSettingsFolder
from .session_settings_snippet import SessionSettingsSnippet

SessionSettings = typing.Union[SessionSettingsFolder, SessionSettingsSnippet, SessionSettingsDevice]
