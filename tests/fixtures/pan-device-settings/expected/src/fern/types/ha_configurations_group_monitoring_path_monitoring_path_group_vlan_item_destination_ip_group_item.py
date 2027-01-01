

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_destination_ip_group_item_failure_condition import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItemFailureCondition,
)


class HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItem(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Destination IP group name
    """

    destination_ip: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Destination IP addresses
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable destination IP group
    """

    failure_condition: typing.Optional[
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItemFailureCondition
    ] = pydantic.Field(default=None)
    """
    Failure condition
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
