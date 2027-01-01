

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .node_capabilities_transports_clearnet import NodeCapabilitiesTransportsClearnet
from .node_capabilities_transports_relay import NodeCapabilitiesTransportsRelay
from .node_capabilities_transports_tor import NodeCapabilitiesTransportsTor


class NodeCapabilitiesTransports(UniversalBaseModel):
    clearnet: typing.Optional[NodeCapabilitiesTransportsClearnet] = None
    tor: typing.Optional[NodeCapabilitiesTransportsTor] = None
    relay: typing.Optional[NodeCapabilitiesTransportsRelay] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
