

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .severity import Severity


class DiagnosticItem(UniversalBaseModel):
    blocking: typing.Optional[bool] = None
    code: str
    confidence: typing.Optional[float] = None
    evidence: typing.Optional[typing.Dict[str, typing.Any]] = None
    message: str
    severity: Severity
    suggestion: typing.Optional[str] = None
    title: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
