

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_format_json_schema_json_schema import ResponseFormatJsonSchemaJsonSchema
from .response_format_json_schema_type import ResponseFormatJsonSchemaType


class ResponseFormatJsonSchema(UniversalBaseModel):
    type: ResponseFormatJsonSchemaType = pydantic.Field()
    """
    The type of response format being defined: `json_schema`
    """

    json_schema: ResponseFormatJsonSchemaJsonSchema

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
