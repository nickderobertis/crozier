

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_interface_ha1backup_link_duplex import HaConfigurationsInterfaceHa1BackupLinkDuplex
from .ha_configurations_interface_ha1backup_link_speed import HaConfigurationsInterfaceHa1BackupLinkSpeed


class HaConfigurationsInterfaceHa1Backup(UniversalBaseModel):
    port: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 backup port
    """

    ip_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 backup IP address
    """

    netmask: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 backup netmask
    """

    gateway: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA1 backup default gateway
    """

    link_speed: typing.Optional[HaConfigurationsInterfaceHa1BackupLinkSpeed] = pydantic.Field(default=None)
    """
    HA1 backup link speed
    """

    link_duplex: typing.Optional[HaConfigurationsInterfaceHa1BackupLinkDuplex] = pydantic.Field(default=None)
    """
    HA1 backup link duplex
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
