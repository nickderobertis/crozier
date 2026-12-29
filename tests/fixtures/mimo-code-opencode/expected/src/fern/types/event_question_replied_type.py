

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventQuestionRepliedType(enum.StrEnum):
    QUESTION_REPLIED = "question.replied"

    def visit(self, question_replied: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventQuestionRepliedType.QUESTION_REPLIED:
            return question_replied()
