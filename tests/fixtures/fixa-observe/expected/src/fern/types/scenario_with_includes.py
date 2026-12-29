

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .evaluation_with_includes import EvaluationWithIncludes


class ScenarioWithIncludes(UniversalBaseModel):
    evaluations: typing.List[EvaluationWithIncludes]
    id: str
    name: str
    instructions: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
