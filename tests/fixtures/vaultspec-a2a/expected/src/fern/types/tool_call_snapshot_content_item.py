

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ToolCallSnapshotContentItem_Diff(UniversalBaseModel):
    content_type: typing.Literal["diff"] = "diff"
    path: str
    old_text: typing.Optional[str] = None
    new_text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ToolCallSnapshotContentItem_Terminal(UniversalBaseModel):
    content_type: typing.Literal["terminal"] = "terminal"
    terminal_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ToolCallSnapshotContentItem_Text(UniversalBaseModel):
    content_type: typing.Literal["text"] = "text"
    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ToolCallSnapshotContentItem = typing_extensions.Annotated[
    typing.Union[
        ToolCallSnapshotContentItem_Diff, ToolCallSnapshotContentItem_Terminal, ToolCallSnapshotContentItem_Text
    ],
    pydantic.Field(discriminator="content_type"),
]
