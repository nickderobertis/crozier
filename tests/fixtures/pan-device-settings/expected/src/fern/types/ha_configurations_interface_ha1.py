

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_interface_ha1encryption import HaConfigurationsInterfaceHa1Encryption
from .ha_configurations_interface_ha1link_duplex import HaConfigurationsInterfaceHa1LinkDuplex
from .ha_configurations_interface_ha1link_speed import HaConfigurationsInterfaceHa1LinkSpeed


class HaConfigurationsInterfaceHa1(UniversalBaseModel):
    port: str = pydantic.Field()
    """
    HA1 port (use 'management' for management port)
    """

    ip_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 IP address (required if port is not management)
    """

    netmask: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 netmask (required if port is not management)
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 default gateway (required if port is not management)
    """

    link_speed: typing.Optional[HaConfigurationsInterfaceHa1LinkSpeed] = pydantic.Field(default=None)
    """
    HA1 link speed
    """

    link_duplex: typing.Optional[HaConfigurationsInterfaceHa1LinkDuplex] = pydantic.Field(default=None)
    """
    HA1 link duplex
    """

    monitor_hold_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    HA1 monitor hold time (milliseconds)
    """

    encryption: typing.Optional[HaConfigurationsInterfaceHa1Encryption] = pydantic.Field(default=None)
    """
    HA1 encryption settings
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
