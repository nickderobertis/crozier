

import typing

from .port_mapping_request import PortMappingRequest

ServiceConfigurationRequestPort = typing.Union[int, str, PortMappingRequest]
