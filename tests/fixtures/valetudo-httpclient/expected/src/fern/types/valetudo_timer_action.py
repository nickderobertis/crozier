

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_timer_action_params import ValetudoTimerActionParams
from .valetudo_timer_action_type import ValetudoTimerActionType


class ValetudoTimerAction(UniversalBaseModel):
    type: typing.Optional[ValetudoTimerActionType] = None
    params: typing.Optional[ValetudoTimerActionParams] = pydantic.Field(default=None)
    """
    These vary depending on the Timer Type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
