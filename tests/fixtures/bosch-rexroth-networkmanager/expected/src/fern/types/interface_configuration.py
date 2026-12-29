

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dhcp_options import DhcpOptions
from .interface_configuration_dhcp_overrides import InterfaceConfigurationDhcpOverrides


class InterfaceConfiguration(UniversalBaseModel):
    """
    Presents the configuration of an interface
    """

    disabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean that describes if the interface should be disabled
    """

    dhcp4: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean that describes if IPv4 DHCP client should be enabled (not supported in mode 'accessPoint' )
    """

    dhcp6: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean that describes if IPv6 DHCP client should be enabled (not supported in mode 'accessPoint' )
    """

    ipv4address: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="ipv4Address"),
        pydantic.Field(alias="ipv4Address", description="A list of static ipv4 addresses in CIDR notation"),
    ] = None
    """
    A list of static ipv4 addresses in CIDR notation
    """

    ipv6address: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="ipv6Address"),
        pydantic.Field(alias="ipv6Address", description="A list of static ipv6 addresses in CIDR notation"),
    ] = None
    """
    A list of static ipv6 addresses in CIDR notation
    """

    gateway4: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gateway to access the network over IPv4 (not supported in mode 'accessPoint' )
    """

    gateway6: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gateway to access the network over IPv6 (not supported in mode 'accessPoint' )
    """

    managed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Describes whether a network interfaces is managed or not. By default every network interface is not managed.
    """

    dhcp_options: typing_extensions.Annotated[
        typing.Optional[DhcpOptions], FieldMetadata(alias="dhcpOptions"), pydantic.Field(alias="dhcpOptions")
    ] = None
    dhcp_overrides: typing_extensions.Annotated[
        typing.Optional[InterfaceConfigurationDhcpOverrides],
        FieldMetadata(alias="dhcpOverrides"),
        pydantic.Field(alias="dhcpOverrides"),
    ] = None
    link_local_ipv4: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="linkLocalIpv4"),
        pydantic.Field(
            alias="linkLocalIpv4",
            description="Set the link local configuration for ipv4 of the interface.\nWith linkLocalIpv4=true, the interface gets an additional ip address in the range 169.254.0.0/16",
        ),
    ] = None
    """
    Set the link local configuration for ipv4 of the interface.
    With linkLocalIpv4=true, the interface gets an additional ip address in the range 169.254.0.0/16
    """

    mtu: typing.Optional[int] = pydantic.Field(default=None)
    """
    Set the mtu size of the interface, changing mtu size requires reboot!
    Value is only valid, if no mtu is received from dhcp.
    If mtu should be changed when mtu value is provided by dhcp, dhcp override useMtu has to be set to false
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
