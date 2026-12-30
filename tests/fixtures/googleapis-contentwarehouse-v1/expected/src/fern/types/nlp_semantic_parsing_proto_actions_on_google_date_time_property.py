

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_proto_actions_on_google_date_time_property_datetime_type import (
    NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType,
)
from .nlp_semantic_parsing_proto_actions_on_google_date_time_property_relative_datetime_type import (
    NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType,
)


class NlpSemanticParsingProtoActionsOnGoogleDateTimeProperty(UniversalBaseModel):
    """
    Represents properties about a matched DateTime value. Will only be populated for @sys.date-time, @sys.date and @sys.time.
    """

    datetime_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType],
        FieldMetadata(alias="datetimeType"),
        pydantic.Field(
            alias="datetimeType",
            description="Since datetime is a superset of date, time and date&time, this field is used to indicate which type the associated DateTime object belongs to.",
        ),
    ] = None
    """
    Since datetime is a superset of date, time and date&time, this field is used to indicate which type the associated DateTime object belongs to.
    """

    relative_datetime_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType],
        FieldMetadata(alias="relativeDatetimeType"),
        pydantic.Field(
            alias="relativeDatetimeType",
            description="The relative relationship between this DateTime value and DateTime&Timezone info provided in ClassifyRequest.",
        ),
    ] = None
    """
    The relative relationship between this DateTime value and DateTime&Timezone info provided in ClassifyRequest.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
