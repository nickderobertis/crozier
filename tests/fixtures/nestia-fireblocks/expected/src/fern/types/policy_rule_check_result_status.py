

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleCheckResultStatus(enum.StrEnum):
    """
    Validation status
    """

    OK = "ok"
    FAILURE = "failure"

    def visit(self, ok: typing.Callable[[], T_Result], failure: typing.Callable[[], T_Result]) -> T_Result:
        if self is PolicyRuleCheckResultStatus.OK:
            return ok()
        if self is PolicyRuleCheckResultStatus.FAILURE:
            return failure()
