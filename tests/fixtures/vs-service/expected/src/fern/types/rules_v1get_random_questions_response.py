

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rules_v1get_random_questions_response_question import RulesV1GetRandomQuestionsResponseQuestion


class RulesV1GetRandomQuestionsResponse(UniversalBaseModel):
    questions: typing.Optional[typing.List[RulesV1GetRandomQuestionsResponseQuestion]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
