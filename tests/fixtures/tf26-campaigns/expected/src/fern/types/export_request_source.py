

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .export_table_in import ExportTableIn


class ExportRequestSource_Report(UniversalBaseModel):
    kind: typing.Literal["report"] = "report"
    report_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ExportRequestSource_Table(UniversalBaseModel):
    kind: typing.Literal["table"] = "table"
    table: ExportTableIn

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ExportRequestSource = typing_extensions.Annotated[
    typing.Union[ExportRequestSource_Report, ExportRequestSource_Table], pydantic.Field(discriminator="kind")
]
