

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .network_adapter_position_network_group import NetworkAdapterPositionNetworkGroup


class NetworkAdapterPosition(UniversalBaseModel):
    """
    The network adapter position.
    """

    network_group: typing_extensions.Annotated[
        typing.Optional[NetworkAdapterPositionNetworkGroup],
        FieldMetadata(alias="networkGroup"),
        pydantic.Field(alias="networkGroup", description="The network group."),
    ] = None
    """
    The network group.
    """

    port: typing.Optional[int] = pydantic.Field(default=None)
    """
    The port.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
