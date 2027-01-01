

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_monitoring_link_monitoring_link_group_item_failure_condition import (
    HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition,
)


class HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItem(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Link group name
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable link group
    """

    failure_condition: typing.Optional[HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition] = (
        pydantic.Field(default=None)
    )
    """
    Failure condition
    """

    interface: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Interfaces to monitor
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
