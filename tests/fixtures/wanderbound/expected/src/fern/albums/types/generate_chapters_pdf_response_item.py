

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.pdf_progress_phase import PdfProgressPhase


class GenerateChaptersPdfResponseItem_Queued(UniversalBaseModel):
    type: typing.Literal["queued"] = "queued"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenerateChaptersPdfResponseItem_Progress(UniversalBaseModel):
    type: typing.Literal["progress"] = "progress"
    phase: PdfProgressPhase
    done: int
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenerateChaptersPdfResponseItem_Done(UniversalBaseModel):
    type: typing.Literal["done"] = "done"
    token: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenerateChaptersPdfResponseItem_Error(UniversalBaseModel):
    type: typing.Literal["error"] = "error"
    detail: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GenerateChaptersPdfResponseItem_Busy(UniversalBaseModel):
    type: typing.Literal["busy"] = "busy"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GenerateChaptersPdfResponseItem = typing_extensions.Annotated[
    typing.Union[
        GenerateChaptersPdfResponseItem_Queued,
        GenerateChaptersPdfResponseItem_Progress,
        GenerateChaptersPdfResponseItem_Done,
        GenerateChaptersPdfResponseItem_Error,
        GenerateChaptersPdfResponseItem_Busy,
    ],
    pydantic.Field(discriminator="type"),
]
