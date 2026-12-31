

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .gateway_id import GatewayId


class NetworkProperties(UniversalBaseModel):
    gateway_id: typing_extensions.Annotated[
        typing.Optional[GatewayId],
        FieldMetadata(alias="gatewayId"),
        pydantic.Field(alias="gatewayId", description="Identifier for Launchpoint-managed VPN gateway."),
    ] = None
    """
    Identifier for Launchpoint-managed VPN gateway.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
