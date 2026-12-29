

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_pty_exited_properties import EventPtyExitedProperties
from .event_pty_exited_type import EventPtyExitedType


class EventPtyExited(UniversalBaseModel):
    type: EventPtyExitedType
    properties: EventPtyExitedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
