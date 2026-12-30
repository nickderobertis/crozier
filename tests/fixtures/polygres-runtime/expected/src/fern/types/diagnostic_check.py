

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .diagnostic_check_status import DiagnosticCheckStatus


class DiagnosticCheck(UniversalBaseModel):
    actual: typing.Optional[str] = None
    code: typing.Optional[str] = None
    count: typing.Optional[int] = None
    expected: typing.Optional[str] = None
    message: str
    name: str
    status: DiagnosticCheckStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
