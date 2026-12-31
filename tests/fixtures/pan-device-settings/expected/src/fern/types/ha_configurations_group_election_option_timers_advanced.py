

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HaConfigurationsGroupElectionOptionTimersAdvanced(UniversalBaseModel):
    """
    Custom advanced timer settings
    """

    additional_master_hold_up_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    Additional master hold up time (milliseconds)
    """

    flap_max: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum flap count
    """

    heartbeat_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Heartbeat interval (milliseconds)
    """

    hello_interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    Hello interval (milliseconds)
    """

    monitor_fail_hold_up_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    Monitor fail hold up time (milliseconds)
    """

    preemption_hold_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    Preemption hold time (milliseconds)
    """

    promotion_hold_time: typing.Optional[int] = pydantic.Field(default=None)
    """
    Promotion hold time (milliseconds)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
