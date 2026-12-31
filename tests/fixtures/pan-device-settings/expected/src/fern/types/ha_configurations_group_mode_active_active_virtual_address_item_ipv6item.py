

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_virtual_address_item_ipv6item_floating import (
    HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloating,
)


class HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6Item(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    IPv6 address or variable name
    """

    floating: typing.Optional[HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloating] = pydantic.Field(
        default=None
    )
    """
    Floating IP configuration
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
