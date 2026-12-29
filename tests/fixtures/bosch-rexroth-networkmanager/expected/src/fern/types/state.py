

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mtu import Mtu
from .route import Route
from .traffic import Traffic


class State(UniversalBaseModel):
    """
    Network state
    """

    traffic: typing.Optional[Traffic] = None
    dns_servers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="dnsServers"),
        pydantic.Field(alias="dnsServers", description="List of dns servers"),
    ] = None
    """
    List of dns servers
    """

    gateway4: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gateway for ipv4
    """

    gateway6: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gateway for ipv6
    """

    routes: typing.Optional[typing.List[Route]] = pydantic.Field(default=None)
    """
    Configured routes
    """

    mtu: typing.Optional[Mtu] = None
    link: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Device is up or down
    """

    transmission_speed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="transmissionSpeed"),
        pydantic.Field(alias="transmissionSpeed", description="Negotiated transfer rate of network interface in MBit"),
    ] = None
    """
    Negotiated transfer rate of network interface in MBit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
