

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListAttemptsRequestStatus(enum.StrEnum):
    SUCCESS = "success"
    FAILED = "failed"

    def visit(self, success: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListAttemptsRequestStatus.SUCCESS:
            return success()
        if self is ListAttemptsRequestStatus.FAILED:
            return failed()
