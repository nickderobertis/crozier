

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SessionPromptAsyncRequestPartsItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SessionPromptAsyncRequestPartsItem_File(UniversalBaseModel):
    type: typing.Literal["file"] = "file"
    path: str
    mime: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SessionPromptAsyncRequestPartsItem_Agent(UniversalBaseModel):
    type: typing.Literal["agent"] = "agent"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SessionPromptAsyncRequestPartsItem_Subtask(UniversalBaseModel):
    type: typing.Literal["subtask"] = "subtask"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SessionPromptAsyncRequestPartsItem = typing_extensions.Annotated[
    typing.Union[
        SessionPromptAsyncRequestPartsItem_Text,
        SessionPromptAsyncRequestPartsItem_File,
        SessionPromptAsyncRequestPartsItem_Agent,
        SessionPromptAsyncRequestPartsItem_Subtask,
    ],
    pydantic.Field(discriminator="type"),
]
