

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .node_capabilities_transports_relay_status import NodeCapabilitiesTransportsRelayStatus


class NodeCapabilitiesTransportsRelay(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Endpoint planning is configured; this alone does not open a tunnel.
    """

    control_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exact WSS control endpoint bound into publication consent and grants.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deterministic identity-bound public origin planned without network activity.
    """

    status: NodeCapabilitiesTransportsRelayStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
