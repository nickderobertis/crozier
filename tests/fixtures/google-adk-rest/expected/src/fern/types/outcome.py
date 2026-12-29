

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Outcome(enum.StrEnum):
    """
    Outcome of the code execution.
    """

    OUTCOME_UNSPECIFIED = "OUTCOME_UNSPECIFIED"
    OUTCOME_OK = "OUTCOME_OK"
    OUTCOME_FAILED = "OUTCOME_FAILED"
    OUTCOME_DEADLINE_EXCEEDED = "OUTCOME_DEADLINE_EXCEEDED"

    def visit(
        self,
        outcome_unspecified: typing.Callable[[], T_Result],
        outcome_ok: typing.Callable[[], T_Result],
        outcome_failed: typing.Callable[[], T_Result],
        outcome_deadline_exceeded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Outcome.OUTCOME_UNSPECIFIED:
            return outcome_unspecified()
        if self is Outcome.OUTCOME_OK:
            return outcome_ok()
        if self is Outcome.OUTCOME_FAILED:
            return outcome_failed()
        if self is Outcome.OUTCOME_DEADLINE_EXCEEDED:
            return outcome_deadline_exceeded()
