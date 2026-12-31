

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SessionSettingsSessionSettingsNat64(UniversalBaseModel):
    ipv6min_network_mtu: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ipv6_min_network_mtu"),
        pydantic.Field(alias="ipv6_min_network_mtu", description="NAT64 IPv6 minimum network MTU"),
    ] = None
    """
    NAT64 IPv6 minimum network MTU
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
