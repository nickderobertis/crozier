

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_mode_active_active_network_configuration_sync_logical_router import (
    HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter,
)
from .ha_configurations_group_mode_active_active_network_configuration_sync_qos import (
    HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos,
)


class HaConfigurationsGroupModeActiveActiveNetworkConfigurationSync(UniversalBaseModel):
    logical_router: typing.Optional[HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter] = (
        pydantic.Field(default=None)
    )
    """
    Sync logical router configuration
    """

    qos: typing.Optional[HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos] = pydantic.Field(
        default=None
    )
    """
    Sync QoS configuration
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
