

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scenario_evaluation_input import ScenarioEvaluationInput


class ScenarioInput(UniversalBaseModel):
    name: str
    instructions: str
    evaluations: typing.List[ScenarioEvaluationInput]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
