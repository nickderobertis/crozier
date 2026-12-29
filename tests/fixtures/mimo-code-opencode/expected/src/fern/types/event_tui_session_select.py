

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_tui_session_select_properties import EventTuiSessionSelectProperties
from .event_tui_session_select_type import EventTuiSessionSelectType


class EventTuiSessionSelect(UniversalBaseModel):
    type: EventTuiSessionSelectType
    properties: EventTuiSessionSelectProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
