

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskPreflightSecurityStatus(enum.StrEnum):
    PASSED = "passed"
    FAILED = "failed"
    NOT_CHECKED = "not_checked"

    def visit(
        self,
        passed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        not_checked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskPreflightSecurityStatus.PASSED:
            return passed()
        if self is TaskPreflightSecurityStatus.FAILED:
            return failed()
        if self is TaskPreflightSecurityStatus.NOT_CHECKED:
            return not_checked()
