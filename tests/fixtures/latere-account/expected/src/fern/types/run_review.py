

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunReview(enum.StrEnum):
    """
    The review mode the run's changes follow, the person's when it started.
    """

    APPLY = "apply"
    ASK = "ask"

    def visit(self, apply: typing.Callable[[], T_Result], ask: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunReview.APPLY:
            return apply()
        if self is RunReview.ASK:
            return ask()
