

import typing

from .general_settings_device import GeneralSettingsDevice
from .general_settings_folder import GeneralSettingsFolder
from .general_settings_snippet import GeneralSettingsSnippet

GeneralSettings = typing.Union[GeneralSettingsFolder, GeneralSettingsSnippet, GeneralSettingsDevice]
