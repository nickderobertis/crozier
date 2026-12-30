

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .diagnostic_item import DiagnosticItem


class DiagnosticReport(UniversalBaseModel):
    dataset_id: str
    dataset_raw_sha256: typing.Optional[str] = None
    doctor_version: typing.Optional[str] = None
    evaluation_blocked: typing.Optional[bool] = None
    generated_at: typing.Optional[dt.datetime] = None
    items: typing.Optional[typing.List[DiagnosticItem]] = None
    report_id: str
    schema_version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
