

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventQuestionAskedType(enum.StrEnum):
    QUESTION_ASKED = "question.asked"

    def visit(self, question_asked: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventQuestionAskedType.QUESTION_ASKED:
            return question_asked()
