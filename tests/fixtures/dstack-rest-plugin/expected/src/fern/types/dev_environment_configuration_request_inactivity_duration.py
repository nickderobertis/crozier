

import typing

from .dev_environment_configuration_request_inactivity_duration_zero import (
    DevEnvironmentConfigurationRequestInactivityDurationZero,
)

DevEnvironmentConfigurationRequestInactivityDuration = typing.Union[
    DevEnvironmentConfigurationRequestInactivityDurationZero, int, bool, str
]
