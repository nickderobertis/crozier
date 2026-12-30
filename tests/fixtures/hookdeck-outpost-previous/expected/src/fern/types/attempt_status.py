

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttemptStatus(enum.StrEnum):
    """
    The attempt status.
    """

    SUCCESS = "success"
    FAILED = "failed"

    def visit(self, success: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AttemptStatus.SUCCESS:
            return success()
        if self is AttemptStatus.FAILED:
            return failed()
