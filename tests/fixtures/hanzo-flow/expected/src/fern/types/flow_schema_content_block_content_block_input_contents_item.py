

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .header_dict import HeaderDict


class FlowSchemaContentBlockContentBlockInputContentsItem_ToolUse(UniversalBaseModel):
    type: typing.Literal["tool_use"] = "tool_use"
    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    name: typing.Optional[str] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    output: typing.Optional[typing.Any] = None
    error: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FlowSchemaContentBlockContentBlockInputContentsItem_Error(UniversalBaseModel):
    type: typing.Literal["error"] = "error"
    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    component: typing.Optional[str] = None
    field: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    solution: typing.Optional[str] = None
    traceback: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FlowSchemaContentBlockContentBlockInputContentsItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FlowSchemaContentBlockContentBlockInputContentsItem_Media(UniversalBaseModel):
    type: typing.Literal["media"] = "media"
    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    urls: typing.List[str]
    caption: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FlowSchemaContentBlockContentBlockInputContentsItem_Code(UniversalBaseModel):
    type: typing.Literal["code"] = "code"
    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    code: str
    language: str
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class FlowSchemaContentBlockContentBlockInputContentsItem_Json(UniversalBaseModel):
    type: typing.Literal["json"] = "json"
    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    data: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


FlowSchemaContentBlockContentBlockInputContentsItem = typing_extensions.Annotated[
    typing.Union[
        FlowSchemaContentBlockContentBlockInputContentsItem_ToolUse,
        FlowSchemaContentBlockContentBlockInputContentsItem_Error,
        FlowSchemaContentBlockContentBlockInputContentsItem_Text,
        FlowSchemaContentBlockContentBlockInputContentsItem_Media,
        FlowSchemaContentBlockContentBlockInputContentsItem_Code,
        FlowSchemaContentBlockContentBlockInputContentsItem_Json,
    ],
    pydantic.Field(discriminator="type"),
]
