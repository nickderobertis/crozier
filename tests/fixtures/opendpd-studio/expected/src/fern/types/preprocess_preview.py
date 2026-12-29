

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .diagnostic_report import DiagnosticReport


class PreprocessPreview(UniversalBaseModel):
    n_samples_after: int
    n_samples_before: int
    record: typing.Dict[str, typing.Any]
    report_after: DiagnosticReport

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
