

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_device_id import HaConfigurationsGroupModeActiveActiveDeviceId
from .ha_configurations_group_mode_active_active_network_configuration import (
    HaConfigurationsGroupModeActiveActiveNetworkConfiguration,
)
from .ha_configurations_group_mode_active_active_session_owner_selection import (
    HaConfigurationsGroupModeActiveActiveSessionOwnerSelection,
)
from .ha_configurations_group_mode_active_active_virtual_address_item import (
    HaConfigurationsGroupModeActiveActiveVirtualAddressItem,
)


class HaConfigurationsGroupModeActiveActive(UniversalBaseModel):
    """
    Active/Active mode settings
    """

    device_id: HaConfigurationsGroupModeActiveActiveDeviceId = pydantic.Field()
    """
    Device ID in HA pair (0 or 1)
    """

    tentative_hold_time: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tentative hold time
    """

    session_owner_selection: typing.Optional[HaConfigurationsGroupModeActiveActiveSessionOwnerSelection] = (
        pydantic.Field(default=None)
    )
    """
    Session owner selection method (choose one)
    """

    network_configuration: typing.Optional[HaConfigurationsGroupModeActiveActiveNetworkConfiguration] = pydantic.Field(
        default=None
    )
    """
    Network configuration sync settings
    """

    virtual_address: typing.Optional[typing.List[HaConfigurationsGroupModeActiveActiveVirtualAddressItem]] = (
        pydantic.Field(default=None)
    )
    """
    Virtual address configurations for Active/Active HA
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
