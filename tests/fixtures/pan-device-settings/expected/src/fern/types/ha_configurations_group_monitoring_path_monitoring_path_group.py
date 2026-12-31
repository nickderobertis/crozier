

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItem,
)
from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItem,
)


class HaConfigurationsGroupMonitoringPathMonitoringPathGroup(UniversalBaseModel):
    vlan: typing.Optional[typing.List[HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItem]] = pydantic.Field(
        default=None
    )
    """
    VLAN path groups
    """

    logical_router: typing.Optional[
        typing.List[HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItem]
    ] = pydantic.Field(default=None)
    """
    Logical router path groups
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
