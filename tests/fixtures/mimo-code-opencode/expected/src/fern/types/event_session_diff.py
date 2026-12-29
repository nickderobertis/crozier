

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_diff_properties import EventSessionDiffProperties
from .event_session_diff_type import EventSessionDiffType


class EventSessionDiff(UniversalBaseModel):
    type: EventSessionDiffType
    properties: EventSessionDiffProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
