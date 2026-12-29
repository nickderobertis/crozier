

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_schema import JsonSchema


class OutputFormat_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class OutputFormat_JsonSchema(UniversalBaseModel):
    type: typing.Literal["json_schema"] = "json_schema"
    schema_: typing_extensions.Annotated[JsonSchema, FieldMetadata(alias="schema"), pydantic.Field(alias="schema")]
    retry_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="retryCount"), pydantic.Field(alias="retryCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


OutputFormat = typing_extensions.Annotated[
    typing.Union[OutputFormat_Text, OutputFormat_JsonSchema], pydantic.Field(discriminator="type")
]
