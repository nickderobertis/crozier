

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_trigger import EventTrigger
from .schedule import Schedule


class Trigger(UniversalBaseModel):
    schedule: typing.Optional[Schedule] = None
    event_trigger: typing_extensions.Annotated[
        typing.Optional[EventTrigger], FieldMetadata(alias="eventTrigger"), pydantic.Field(alias="eventTrigger")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
