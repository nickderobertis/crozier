

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_question_rejected_type import EventQuestionRejectedType
from .question_rejected import QuestionRejected


class EventQuestionRejected(UniversalBaseModel):
    type: EventQuestionRejectedType
    properties: QuestionRejected

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
