

import typing

from .service_settings_device import ServiceSettingsDevice
from .service_settings_folder import ServiceSettingsFolder
from .service_settings_snippet import ServiceSettingsSnippet

ServiceSettings = typing.Union[ServiceSettingsFolder, ServiceSettingsSnippet, ServiceSettingsDevice]
