

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .network_id import NetworkId
from .network_id_routing_policy import NetworkIdRoutingPolicy


class NetworkIdResponse(NetworkId):
    routing_policy: typing_extensions.Annotated[
        typing.Optional[NetworkIdRoutingPolicy],
        FieldMetadata(alias="routingPolicy"),
        pydantic.Field(alias="routingPolicy"),
    ] = None
    is_discoverable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDiscoverable"),
        pydantic.Field(alias="isDiscoverable", description="The specific network is discoverable."),
    ] = None
    """
    The specific network is discoverable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
