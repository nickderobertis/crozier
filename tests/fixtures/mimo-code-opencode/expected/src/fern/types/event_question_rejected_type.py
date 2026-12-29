

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventQuestionRejectedType(enum.StrEnum):
    QUESTION_REJECTED = "question.rejected"

    def visit(self, question_rejected: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventQuestionRejectedType.QUESTION_REJECTED:
            return question_rejected()
