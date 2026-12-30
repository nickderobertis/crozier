

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_trigger_request import EventTriggerRequest
from .schedule_request import ScheduleRequest


class TriggerRequest(UniversalBaseModel):
    schedule: typing.Optional[ScheduleRequest] = None
    event_trigger: typing_extensions.Annotated[
        typing.Optional[EventTriggerRequest], FieldMetadata(alias="eventTrigger"), pydantic.Field(alias="eventTrigger")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
