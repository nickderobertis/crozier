

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_virtual_address_item_ip_item import (
    HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItem,
)
from .ha_configurations_group_mode_active_active_virtual_address_item_ipv6item import (
    HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6Item,
)


class HaConfigurationsGroupModeActiveActiveVirtualAddressItem(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Virtual address group name (interface or variable name)
    """

    ip: typing.Optional[typing.List[HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItem]] = pydantic.Field(
        default=None
    )
    """
    IPv4 address entries
    """

    ipv6: typing.Optional[typing.List[HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6Item]] = (
        pydantic.Field(default=None)
    )
    """
    IPv6 address entries
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
