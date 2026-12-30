

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_proto_actions_on_google_date_time import NlpSemanticParsingProtoActionsOnGoogleDateTime
from .nlp_semantic_parsing_proto_actions_on_google_typed_value import NlpSemanticParsingProtoActionsOnGoogleTypedValue


class NlpSemanticParsingProtoActionsOnGoogleSlotValueSingleValue(UniversalBaseModel):
    """
    Represents an actual value.
    """

    date_time_value: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingProtoActionsOnGoogleDateTime],
        FieldMetadata(alias="dateTimeValue"),
        pydantic.Field(alias="dateTimeValue", description="Represents date or time."),
    ] = None
    """
    Represents date or time.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Represents a string value."),
    ] = None
    """
    Represents a string value.
    """

    type_value: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingProtoActionsOnGoogleTypedValue],
        FieldMetadata(alias="typeValue"),
        pydantic.Field(
            alias="typeValue",
            description="This field is only populated by on-device Heron. This field should not be populated by any other service.",
        ),
    ] = None
    """
    This field is only populated by on-device Heron. This field should not be populated by any other service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
