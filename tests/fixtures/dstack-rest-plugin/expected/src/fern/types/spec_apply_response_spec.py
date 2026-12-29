

import typing

from .fleet_spec_request import FleetSpecRequest
from .gateway_spec_request import GatewaySpecRequest
from .run_spec_request import RunSpecRequest
from .volume_spec_request import VolumeSpecRequest

SpecApplyResponseSpec = typing.Union[RunSpecRequest, FleetSpecRequest, VolumeSpecRequest, GatewaySpecRequest]
