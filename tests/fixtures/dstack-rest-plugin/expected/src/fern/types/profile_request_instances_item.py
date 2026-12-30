

import typing

from .fleet_instance_selector_request import FleetInstanceSelectorRequest
from .instance_hostname_selector_request import InstanceHostnameSelectorRequest
from .instance_name_selector_request import InstanceNameSelectorRequest

ProfileRequestInstancesItem = typing.Union[
    InstanceNameSelectorRequest, InstanceHostnameSelectorRequest, FleetInstanceSelectorRequest, str
]
