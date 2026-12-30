

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .status_result_integrity_grade_basis import StatusResultIntegrityGradeBasis
from .status_result_integrity_grade_grade import StatusResultIntegrityGradeGrade


class StatusResultIntegrityGrade(UniversalBaseModel):
    basis: StatusResultIntegrityGradeBasis
    evaluated_at: dt.datetime
    grade: StatusResultIntegrityGradeGrade
    reevaluation_interval_seconds: int
    store: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
