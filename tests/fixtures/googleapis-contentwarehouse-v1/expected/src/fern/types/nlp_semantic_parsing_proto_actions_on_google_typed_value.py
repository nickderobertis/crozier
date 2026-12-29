

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_proto_actions_on_google_date_time import NlpSemanticParsingProtoActionsOnGoogleDateTime


class NlpSemanticParsingProtoActionsOnGoogleTypedValue(UniversalBaseModel):
    """
    Used by on-device Heron. Contains information about the type of slot value returned.
    """

    bool_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boolValue"),
        pydantic.Field(alias="boolValue", description="Represents a boolean value."),
    ] = None
    """
    Represents a boolean value.
    """

    date_time_value: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingProtoActionsOnGoogleDateTime],
        FieldMetadata(alias="dateTimeValue"),
        pydantic.Field(alias="dateTimeValue", description="Represents date or time."),
    ] = None
    """
    Represents date or time.
    """

    number_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numberValue"),
        pydantic.Field(
            alias="numberValue",
            description="Represents number value. In accordance to ParamValue fields(https://source.corp.google.com/piper///depot/google3/third_party/java_src/appactions/proto/app_actions_data.proto;rcl=431529042;l=12)",
        ),
    ] = None
    """
    Represents number value. In accordance to ParamValue fields(https://source.corp.google.com/piper///depot/google3/third_party/java_src/appactions/proto/app_actions_data.proto;rcl=431529042;l=12)
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Represents a string value."),
    ] = None
    """
    Represents a string value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
