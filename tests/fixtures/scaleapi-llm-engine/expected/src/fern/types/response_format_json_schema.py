

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_schema import JsonSchema


class ResponseFormatJsonSchema(UniversalBaseModel):
    json_schema: JsonSchema = pydantic.Field()
    """
    Structured Outputs configuration options, including a JSON Schema.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
