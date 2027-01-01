

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_link_monitoring import HaConfigurationsGroupMonitoringLinkMonitoring
from .ha_configurations_group_monitoring_path_monitoring import HaConfigurationsGroupMonitoringPathMonitoring


class HaConfigurationsGroupMonitoring(UniversalBaseModel):
    path_monitoring: typing.Optional[HaConfigurationsGroupMonitoringPathMonitoring] = None
    link_monitoring: typing.Optional[HaConfigurationsGroupMonitoringLinkMonitoring] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
