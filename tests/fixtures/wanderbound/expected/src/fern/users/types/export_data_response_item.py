

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExportDataResponseItem_Progress(UniversalBaseModel):
    type: typing.Literal["progress"] = "progress"
    files_done: int
    files_total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ExportDataResponseItem_Done(UniversalBaseModel):
    type: typing.Literal["done"] = "done"
    token: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ExportDataResponseItem_Error(UniversalBaseModel):
    type: typing.Literal["error"] = "error"
    detail: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ExportDataResponseItem = typing_extensions.Annotated[
    typing.Union[ExportDataResponseItem_Progress, ExportDataResponseItem_Done, ExportDataResponseItem_Error],
    pydantic.Field(discriminator="type"),
]
