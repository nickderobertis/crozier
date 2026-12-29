

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_session_cwd_properties import EventSessionCwdProperties
from .event_session_cwd_type import EventSessionCwdType


class EventSessionCwd(UniversalBaseModel):
    type: EventSessionCwdType
    properties: EventSessionCwdProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
