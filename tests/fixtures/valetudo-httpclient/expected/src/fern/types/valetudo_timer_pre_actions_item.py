

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_timer_pre_actions_item_params import ValetudoTimerPreActionsItemParams
from .valetudo_timer_pre_actions_item_type import ValetudoTimerPreActionsItemType


class ValetudoTimerPreActionsItem(UniversalBaseModel):
    type: typing.Optional[ValetudoTimerPreActionsItemType] = None
    params: typing.Optional[ValetudoTimerPreActionsItemParams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
