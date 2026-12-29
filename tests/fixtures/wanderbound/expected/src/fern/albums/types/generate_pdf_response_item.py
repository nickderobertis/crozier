

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.pdf_progress_phase import PdfProgressPhase


class GeneratePdfResponseItem_Queued(UniversalBaseModel):
    type: typing.Literal["queued"] = "queued"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeneratePdfResponseItem_Progress(UniversalBaseModel):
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


class GeneratePdfResponseItem_Done(UniversalBaseModel):
    type: typing.Literal["done"] = "done"
    token: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeneratePdfResponseItem_Error(UniversalBaseModel):
    type: typing.Literal["error"] = "error"
    detail: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeneratePdfResponseItem_Busy(UniversalBaseModel):
    type: typing.Literal["busy"] = "busy"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GeneratePdfResponseItem = typing_extensions.Annotated[
    typing.Union[
        GeneratePdfResponseItem_Queued,
        GeneratePdfResponseItem_Progress,
        GeneratePdfResponseItem_Done,
        GeneratePdfResponseItem_Error,
        GeneratePdfResponseItem_Busy,
    ],
    pydantic.Field(discriminator="type"),
]
