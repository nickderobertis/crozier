

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_path_monitoring_failure_condition import (
    HaConfigurationsGroupMonitoringPathMonitoringFailureCondition,
)
from .ha_configurations_group_monitoring_path_monitoring_path_group import (
    HaConfigurationsGroupMonitoringPathMonitoringPathGroup,
)


class HaConfigurationsGroupMonitoringPathMonitoring(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable path monitoring
    """

    failure_condition: typing.Optional[HaConfigurationsGroupMonitoringPathMonitoringFailureCondition] = pydantic.Field(
        default=None
    )
    """
    Path monitoring failure condition
    """

    path_group: typing.Optional[HaConfigurationsGroupMonitoringPathMonitoringPathGroup] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
