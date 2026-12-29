

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_date import GoogleTypeDate
from .google_type_time_of_day import GoogleTypeTimeOfDay
from .google_type_time_zone import GoogleTypeTimeZone
from .nlp_semantic_parsing_proto_actions_on_google_date_time_property import (
    NlpSemanticParsingProtoActionsOnGoogleDateTimeProperty,
)


class NlpSemanticParsingProtoActionsOnGoogleDateTime(UniversalBaseModel):
    """
    Represents datetime. It can be @sys.date, @sys.time or, in some cases, @sys.date-time. Our platform doesn't track seconds, so this field is omitted. Number of seconds should be considered 0. Hour and minute can be 0 in case of dates. In case of time and dateTime, hours and minutes will represent actual time, even if both of them are 0.
    """

    date: typing.Optional[GoogleTypeDate] = pydantic.Field(default=None)
    """
    Date value. Note, that month and day are 1 based. If this DateTime is a PARTIAL datetime, then fields have value -1, which means these fields are inferred rather than derived directly from query.
    """

    property: typing.Optional[NlpSemanticParsingProtoActionsOnGoogleDateTimeProperty] = pydantic.Field(default=None)
    """
    Property of this DateTime value that can be used to match user specification of parameters, e.g. date.recent.
    """

    time: typing.Optional[GoogleTypeTimeOfDay] = pydantic.Field(default=None)
    """
    Time value. Only hours and minutes are used. Hours are in 24h format.
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[GoogleTypeTimeZone],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(
            alias="timeZone", description="Timezone field specified only if this DateTime has type TIME or DATETIME."
        ),
    ] = None
    """
    Timezone field specified only if this DateTime has type TIME or DATETIME.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
