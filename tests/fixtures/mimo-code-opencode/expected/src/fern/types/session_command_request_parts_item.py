

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_part_source import FilePartSource
from .session_command_request_parts_item_text_time import SessionCommandRequestPartsItemTextTime


class SessionCommandRequestPartsItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    id: typing.Optional[str] = None
    text: str
    synthetic: typing.Optional[bool] = None
    ignored: typing.Optional[bool] = None
    time: typing.Optional[SessionCommandRequestPartsItemTextTime] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SessionCommandRequestPartsItem_File(UniversalBaseModel):
    type: typing.Literal["file"] = "file"
    id: typing.Optional[str] = None
    mime: str
    filename: typing.Optional[str] = None
    url: str
    source: typing.Optional[FilePartSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SessionCommandRequestPartsItem = typing_extensions.Annotated[
    typing.Union[SessionCommandRequestPartsItem_Text, SessionCommandRequestPartsItem_File],
    pydantic.Field(discriminator="type"),
]
