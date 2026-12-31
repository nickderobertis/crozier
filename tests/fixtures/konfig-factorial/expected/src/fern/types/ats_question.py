

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ats_question_question_type import AtsQuestionQuestionType


class AtsQuestion(UniversalBaseModel):
    id: float
    label: str
    position: float
    mandatory: bool
    question_type: AtsQuestionQuestionType
    options: typing.Optional[typing.List[str]] = None
    ats_job_posting_id: float
    created_at: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
