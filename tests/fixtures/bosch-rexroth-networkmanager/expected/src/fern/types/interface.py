

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .arp_protocol_hardware_id import ArpProtocolHardwareId
from .kinds import Kinds
from .modes import Modes


class Interface(UniversalBaseModel):
    """
    Static properties and status information of an interface
    """

    name: str = pydantic.Field()
    """
    The name of the interface
    """

    hardware_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hardwareAddress"),
        pydantic.Field(
            alias="hardwareAddress",
            description="The hardware address of the interface. For ethernet based networks, the hardware address may be referred to as the mac address.",
        ),
    ] = None
    """
    The hardware address of the interface. For ethernet based networks, the hardware address may be referred to as the mac address.
    """

    link: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean that describes the current link status of an interface
    """

    disabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean that determines the current status of an interface
    """

    kind: typing.Optional[Kinds] = None
    mode: typing.Optional[Modes] = None
    ip_forwarding: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ipForwarding"),
        pydantic.Field(alias="ipForwarding", description="Enables ip forwarding for network interface"),
    ] = None
    """
    Enables ip forwarding for network interface
    """

    arp_type: typing_extensions.Annotated[
        typing.Optional[ArpProtocolHardwareId], FieldMetadata(alias="arpType"), pydantic.Field(alias="arpType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
