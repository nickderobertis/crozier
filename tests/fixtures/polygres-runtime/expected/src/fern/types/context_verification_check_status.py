

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextVerificationCheckStatus(enum.StrEnum):
    PASS = "pass"
    FAIL = "fail"
    SKIPPED = "skipped"

    def visit(
        self,
        pass_: typing.Callable[[], T_Result],
        fail: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextVerificationCheckStatus.PASS:
            return pass_()
        if self is ContextVerificationCheckStatus.FAIL:
            return fail()
        if self is ContextVerificationCheckStatus.SKIPPED:
            return skipped()
