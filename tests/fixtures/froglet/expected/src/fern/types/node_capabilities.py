

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_info import IdentityInfo
from .node_capabilities_discovery import NodeCapabilitiesDiscovery
from .node_capabilities_execution import NodeCapabilitiesExecution
from .node_capabilities_faas import NodeCapabilitiesFaas
from .node_capabilities_limits import NodeCapabilitiesLimits
from .node_capabilities_payments import NodeCapabilitiesPayments
from .node_capabilities_transports import NodeCapabilitiesTransports


class NodeCapabilities(UniversalBaseModel):
    """
    Full capability advertisement returned by `/v1/node/capabilities`.
    """

    api_version: str
    version: str = pydantic.Field()
    """
    Froglet node binary version (semver).
    """

    identity: IdentityInfo
    discovery: NodeCapabilitiesDiscovery
    transports: NodeCapabilitiesTransports
    execution: NodeCapabilitiesExecution
    limits: NodeCapabilitiesLimits
    pricing: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Provider pricing configuration (structure mirrors `PricingInfo`).
    """

    payments: NodeCapabilitiesPayments
    faas: NodeCapabilitiesFaas

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
