

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_destination_ip_group_item import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItem,
)
from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_failure_condition import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemFailureCondition,
)


class HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItem(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    VLAN path group name
    """

    source_ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source IP address
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable VLAN path group
    """

    failure_condition: typing.Optional[
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemFailureCondition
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
        typing.List[HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItem]
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
