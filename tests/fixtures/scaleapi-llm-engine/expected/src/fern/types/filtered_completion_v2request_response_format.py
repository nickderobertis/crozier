

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_schema import JsonSchema


class FilteredCompletionV2RequestResponseFormat_Text(UniversalBaseModel):
    """
    Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.
    """

    type: typing.Literal["text"] = "text"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FilteredCompletionV2RequestResponseFormat_JsonSchema(UniversalBaseModel):
    """
    Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.
    """

    type: typing.Literal["json_schema"] = "json_schema"
    json_schema: JsonSchema

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FilteredCompletionV2RequestResponseFormat_JsonObject(UniversalBaseModel):
    """
    Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.
    """

    type: typing.Literal["json_object"] = "json_object"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


FilteredCompletionV2RequestResponseFormat = typing_extensions.Annotated[
    typing.Union[
        FilteredCompletionV2RequestResponseFormat_Text,
        FilteredCompletionV2RequestResponseFormat_JsonSchema,
        FilteredCompletionV2RequestResponseFormat_JsonObject,
    ],
    pydantic.Field(discriminator="type"),
]
