

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_virtual_address_item_ipv6item_floating_device_priority import (
    HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloatingDevicePriority,
)


class HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloating(UniversalBaseModel):
    """
    Floating IP configuration
    """

    bind_to_active_primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Bind to active primary device
    """

    device_priority: typing.Optional[
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloatingDevicePriority
    ] = pydantic.Field(default=None)
    """
    Device priority settings for failover
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
