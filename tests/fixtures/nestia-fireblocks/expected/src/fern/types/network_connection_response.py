

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_change_request_status import ConfigChangeRequestStatus
from .network_channel import NetworkChannel
from .network_connection_routing_policy import NetworkConnectionRoutingPolicy
from .network_id import NetworkId


class NetworkConnectionResponse(UniversalBaseModel):
    id: str
    local_channel: typing_extensions.Annotated[
        typing.Optional[NetworkChannel],
        FieldMetadata(alias="localChannel"),
        pydantic.Field(alias="localChannel", description="Deprecated - Replaced by `localNetworkId`"),
    ] = None
    """
    Deprecated - Replaced by `localNetworkId`
    """

    remote_channel: typing_extensions.Annotated[
        typing.Optional[NetworkChannel],
        FieldMetadata(alias="remoteChannel"),
        pydantic.Field(alias="remoteChannel", description="Deprecated - Replaced by `remoteNetworkId`"),
    ] = None
    """
    Deprecated - Replaced by `remoteNetworkId`
    """

    status: ConfigChangeRequestStatus
    local_network_id: typing_extensions.Annotated[
        NetworkId, FieldMetadata(alias="localNetworkId"), pydantic.Field(alias="localNetworkId")
    ]
    remote_network_id: typing_extensions.Annotated[
        NetworkId, FieldMetadata(alias="remoteNetworkId"), pydantic.Field(alias="remoteNetworkId")
    ]
    routing_policy: typing_extensions.Annotated[
        NetworkConnectionRoutingPolicy, FieldMetadata(alias="routingPolicy"), pydantic.Field(alias="routingPolicy")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
