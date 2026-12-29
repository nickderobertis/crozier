

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .evaluation_with_includes import EvaluationWithIncludes
from .general_evaluation import GeneralEvaluation


class GeneralEvaluationWithIncludes(GeneralEvaluation):
    evaluation: typing.Optional[EvaluationWithIncludes] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
