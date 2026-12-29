

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextDiagnosticCheckStatus(enum.StrEnum):
    PASS = "pass"
    WARNING = "warning"
    FAIL = "fail"
    SKIPPED = "skipped"

    def visit(
        self,
        pass_: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        fail: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextDiagnosticCheckStatus.PASS:
            return pass_()
        if self is ContextDiagnosticCheckStatus.WARNING:
            return warning()
        if self is ContextDiagnosticCheckStatus.FAIL:
            return fail()
        if self is ContextDiagnosticCheckStatus.SKIPPED:
            return skipped()
