

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_question_replied_type import EventQuestionRepliedType
from .question_replied import QuestionReplied


class EventQuestionReplied(UniversalBaseModel):
    type: EventQuestionRepliedType
    properties: QuestionReplied

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
