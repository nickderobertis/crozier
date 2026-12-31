

import typing

from .authentication_settings_device import AuthenticationSettingsDevice
from .authentication_settings_folder import AuthenticationSettingsFolder
from .authentication_settings_snippet import AuthenticationSettingsSnippet

AuthenticationSettings = typing.Union[
    AuthenticationSettingsFolder, AuthenticationSettingsSnippet, AuthenticationSettingsDevice
]
