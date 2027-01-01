

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_link_monitoring_failure_condition import (
    HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition,
)
from .ha_configurations_group_monitoring_link_monitoring_link_group_item import (
    HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItem,
)


class HaConfigurationsGroupMonitoringLinkMonitoring(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable link monitoring
    """

    failure_condition: typing.Optional[HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition] = pydantic.Field(
        default=None
    )
    """
    Failure condition
    """

    link_group: typing.Optional[typing.List[HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItem]] = (
        pydantic.Field(default=None)
    )
    """
    Link groups
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
