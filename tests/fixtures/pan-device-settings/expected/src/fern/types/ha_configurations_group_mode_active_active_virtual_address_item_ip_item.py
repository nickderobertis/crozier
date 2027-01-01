

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_virtual_address_item_ip_item_floating import (
    HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloating,
)


class HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItem(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    IP address or variable name
    """

    floating: typing.Optional[HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloating] = pydantic.Field(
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
