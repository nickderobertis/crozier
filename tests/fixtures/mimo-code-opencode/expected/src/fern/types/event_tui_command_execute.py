

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_tui_command_execute_properties import EventTuiCommandExecuteProperties
from .event_tui_command_execute_type import EventTuiCommandExecuteType


class EventTuiCommandExecute(UniversalBaseModel):
    type: EventTuiCommandExecuteType
    properties: EventTuiCommandExecuteProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
