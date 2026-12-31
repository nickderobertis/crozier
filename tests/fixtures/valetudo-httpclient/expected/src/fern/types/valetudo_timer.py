

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_timer_action import ValetudoTimerAction
from .valetudo_timer_pre_actions_item import ValetudoTimerPreActionsItem


class ValetudoTimer(UniversalBaseModel):
    """
    Everything time-related is in UTC
    """

    id: typing.Optional[str] = None
    enabled: bool
    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional user-defined label for the timer
    """

    dow: typing.List[float] = pydantic.Field()
    """
    Day of Week
    Sunday = 0, Monday = 1, ... Saturday = 6
    """

    hour: float
    minute: float
    action: ValetudoTimerAction
    pre_actions: typing.Optional[typing.List[ValetudoTimerPreActionsItem]] = pydantic.Field(default=None)
    """
    Actions to run before the main action (e.g. set fan speed to x)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
