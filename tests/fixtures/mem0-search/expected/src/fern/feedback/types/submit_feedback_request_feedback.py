

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SubmitFeedbackRequestFeedback(enum.StrEnum):
    """
    Type of feedback
    """

    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    VERY_NEGATIVE = "VERY_NEGATIVE"

    def visit(
        self,
        positive: typing.Callable[[], T_Result],
        negative: typing.Callable[[], T_Result],
        very_negative: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubmitFeedbackRequestFeedback.POSITIVE:
            return positive()
        if self is SubmitFeedbackRequestFeedback.NEGATIVE:
            return negative()
        if self is SubmitFeedbackRequestFeedback.VERY_NEGATIVE:
            return very_negative()
