

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_destination_ip_group_item import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItem,
)
from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_failure_condition import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemFailureCondition,
)


class HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItem(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Logical router name
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable path group
    """

    failure_condition: typing.Optional[
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemFailureCondition
    ] = pydantic.Field(default=None)
    """
    Failure condition
    """

    ping_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Ping interval (milliseconds)
    """

    ping_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Ping count
    """

    destination_ip_group: typing.Optional[
        typing.List[HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItem]
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
