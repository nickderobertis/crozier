

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Ipv4Config(UniversalBaseModel):
    """
    Details related to the IPv4 address configuration.
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IPv4 gateway of the network adapter.
    """

    ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ipAddress"),
        pydantic.Field(alias="ipAddress", description="The IPv4 address of the network adapter."),
    ] = None
    """
    The IPv4 address of the network adapter.
    """

    subnet: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IPv4 subnet of the network adapter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
