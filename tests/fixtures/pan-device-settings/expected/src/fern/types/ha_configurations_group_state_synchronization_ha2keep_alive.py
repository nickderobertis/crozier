

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ha_configurations_group_state_synchronization_ha2keep_alive_action import (
    HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction,
)


class HaConfigurationsGroupStateSynchronizationHa2KeepAlive(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable HA2 keep-alives
    """

    action: typing.Optional[HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction] = pydantic.Field(default=None)
    """
    Keep-alive action
    """

    threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    Keep-alive threshold (milliseconds)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
