

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_event_holiday import NlpSemanticParsingDatetimeEventHoliday
from .nlp_semantic_parsing_datetime_event_sun_event import NlpSemanticParsingDatetimeEventSunEvent
from .nlp_semantic_parsing_datetime_event_type import NlpSemanticParsingDatetimeEventType
from .nlp_semantic_parsing_datetime_moon_event_info import NlpSemanticParsingDatetimeMoonEventInfo


class NlpSemanticParsingDatetimeEvent(UniversalBaseModel):
    """
    This message is defined to be a representation of events that could interact with datetimes expressions through composition by shifting or fetching. For "native" datetime events like sunset, sunrise, etc the type is enough, but this should be extended as needed to represent richer event information.
    """

    holiday: typing.Optional[NlpSemanticParsingDatetimeEventHoliday] = None
    moon_event: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeMoonEventInfo],
        FieldMetadata(alias="moonEvent"),
        pydantic.Field(alias="moonEvent"),
    ] = None
    sun_event: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeEventSunEvent],
        FieldMetadata(alias="sunEvent"),
        pydantic.Field(alias="sunEvent"),
    ] = None
    type: typing.Optional[NlpSemanticParsingDatetimeEventType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
