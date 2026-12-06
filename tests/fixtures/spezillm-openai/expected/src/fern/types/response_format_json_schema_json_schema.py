

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .response_format_json_schema_schema import ResponseFormatJsonSchemaSchema


class ResponseFormatJsonSchemaJsonSchema(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of what the response format is for, used by the model to determine how to respond in the format.
    """

    name: str = pydantic.Field()
    """
    The name of the response format. Must be a-z, A-Z, 0-9, or contain underscores and dashes, with a maximum length of 64.
    """

    schema_: typing_extensions.Annotated[
        typing.Optional[ResponseFormatJsonSchemaSchema], FieldMetadata(alias="schema"), pydantic.Field(alias="schema")
    ] = None
    strict: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to enable strict schema adherence when generating the output. If set to true, the model will always follow the exact schema defined in the `schema` field. Only a subset of JSON Schema is supported when `strict` is `true`. To learn more, read the [Structured Outputs guide](/docs/guides/structured-outputs).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
