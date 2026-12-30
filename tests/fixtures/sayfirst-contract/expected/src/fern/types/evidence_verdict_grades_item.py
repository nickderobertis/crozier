

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evidence_verdict_grades_item_grade import EvidenceVerdictGradesItemGrade


class EvidenceVerdictGradesItem(UniversalBaseModel):
    connection_id: str
    grade: EvidenceVerdictGradesItemGrade

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
