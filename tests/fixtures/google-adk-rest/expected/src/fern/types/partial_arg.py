

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .partial_arg_null_value import PartialArgNullValue


class PartialArg(UniversalBaseModel):
    """
    Partial argument value of the function call.

    This data type is not supported in Gemini API.
    """

    bool_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="boolValue"),
        pydantic.Field(alias="boolValue", description="Optional. Represents a boolean value."),
    ] = None
    """
    Optional. Represents a boolean value.
    """

    json_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsonPath"),
        pydantic.Field(
            alias="jsonPath",
            description='Required. A JSON Path (RFC 9535) to the argument being streamed. https://datatracker.ietf.org/doc/html/rfc9535. e.g. "$.foo.bar[0].data".',
        ),
    ] = None
    """
    Required. A JSON Path (RFC 9535) to the argument being streamed. https://datatracker.ietf.org/doc/html/rfc9535. e.g. "$.foo.bar[0].data".
    """

    null_value: typing_extensions.Annotated[
        typing.Optional[PartialArgNullValue],
        FieldMetadata(alias="nullValue"),
        pydantic.Field(alias="nullValue", description="Optional. Represents a null value."),
    ] = None
    """
    Optional. Represents a null value.
    """

    number_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numberValue"),
        pydantic.Field(alias="numberValue", description="Optional. Represents a double value."),
    ] = None
    """
    Optional. Represents a double value.
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="Optional. Represents a string value."),
    ] = None
    """
    Optional. Represents a string value.
    """

    will_continue: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="willContinue"),
        pydantic.Field(
            alias="willContinue",
            description="Optional. Whether this is not the last part of the same json_path. If true, another PartialArg message for the current json_path is expected to follow.",
        ),
    ] = None
    """
    Optional. Whether this is not the last part of the same json_path. If true, another PartialArg message for the current json_path is expected to follow.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
