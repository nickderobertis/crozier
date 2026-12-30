

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OutputCheckState(enum.StrEnum):
    PASSED = "passed"
    FAILED = "failed"
    NOT_CONFIGURED = "not_configured"
    NOT_ASSESSED = "not_assessed"

    def visit(
        self,
        passed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        not_configured: typing.Callable[[], T_Result],
        not_assessed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OutputCheckState.PASSED:
            return passed()
        if self is OutputCheckState.FAILED:
            return failed()
        if self is OutputCheckState.NOT_CONFIGURED:
            return not_configured()
        if self is OutputCheckState.NOT_ASSESSED:
            return not_assessed()
