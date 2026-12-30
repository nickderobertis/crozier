

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .schedule_input_type import ScheduleInputType
from .schedule_input_value import ScheduleInputValue


class ScheduleInput(UniversalBaseModel):
    type: ScheduleInputType
    value: ScheduleInputValue

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
