

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class AcceptDeviceInviteResponseDevice(UniversalBaseModel):
    """
    Information about the device being shared.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The `nodeId` for the device.
    """

    os: typing.Optional[str] = pydantic.Field(default=None)
    """
    The operating system that the device is running.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the device.
    """

    fqdn: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MagicDNS name of the device.
    Learn more about MagicDNS at https://tailscale.com/kb/1081/.
    """

    ipv4: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IPv4 address of the device.
    """

    ipv6: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IPv6 address of the device.
    """

    include_exit_node: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeExitNode"),
        pydantic.Field(
            alias="includeExitNode",
            description="Specifies whether the invited user is able to use the\ndevice as an exit node when the device is advertising as one.",
        ),
    ] = None
    """
    Specifies whether the invited user is able to use the
    device as an exit node when the device is advertising as one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
