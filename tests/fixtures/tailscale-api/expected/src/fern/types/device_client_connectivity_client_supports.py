

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeviceClientConnectivityClientSupports(UniversalBaseModel):
    """
    Identifies features supported by the client.
    """

    hair_pinning: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hairPinning"),
        pydantic.Field(
            alias="hairPinning", description="This information is no longer tracked and will always be null."
        ),
    ] = None
    """
    This information is no longer tracked and will always be null.
    """

    ipv6: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' if the device OS supports IPv6,
    regardless of whether IPv6 internet connectivity is available.
    """

    pcp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' if PCP port-mapping service exists on your router.
    """

    pmp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' if NAT-PMP port-mapping service exists on your router.
    """

    udp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' if UDP traffic is enabled on the current network;
    if 'false', Tailscale may be unable to make direct connections, and will rely on our DERP servers.
    """

    upnp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    'true' if UPnP port-mapping service exists on your router.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
