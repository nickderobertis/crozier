

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_type import EventType


class EventQuery(UniversalBaseModel):
    query: str
    event_type: typing_extensions.Annotated[
        typing.Optional[EventType], FieldMetadata(alias="eventType"), pydantic.Field(alias="eventType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
