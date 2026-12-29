

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_tui_prompt_append_properties import EventTuiPromptAppendProperties
from .event_tui_prompt_append_type import EventTuiPromptAppendType


class EventTuiPromptAppend(UniversalBaseModel):
    type: EventTuiPromptAppendType
    properties: EventTuiPromptAppendProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
