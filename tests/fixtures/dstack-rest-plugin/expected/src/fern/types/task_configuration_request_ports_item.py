

import typing

from .port_mapping_request import PortMappingRequest

TaskConfigurationRequestPortsItem = typing.Union[int, str, PortMappingRequest]
