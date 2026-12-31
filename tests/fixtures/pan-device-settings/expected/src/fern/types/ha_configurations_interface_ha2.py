

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_interface_ha2link_duplex import HaConfigurationsInterfaceHa2LinkDuplex
from .ha_configurations_interface_ha2link_speed import HaConfigurationsInterfaceHa2LinkSpeed


class HaConfigurationsInterfaceHa2(UniversalBaseModel):
    port: str = pydantic.Field()
    """
    HA2 port
    """

    ip_address: str = pydantic.Field()
    """
    HA2 IP address
    """

    netmask: str = pydantic.Field()
    """
    HA2 netmask
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA2 default gateway
    """

    link_speed: typing.Optional[HaConfigurationsInterfaceHa2LinkSpeed] = pydantic.Field(default=None)
    """
    HA2 link speed
    """

    link_duplex: typing.Optional[HaConfigurationsInterfaceHa2LinkDuplex] = pydantic.Field(default=None)
    """
    HA2 link duplex
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
