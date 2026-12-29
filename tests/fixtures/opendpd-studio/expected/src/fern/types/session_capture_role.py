

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionCaptureRole(enum.StrEnum):
    WITH_DPD = "with_dpd"
    WITHOUT_DPD = "without_dpd"

    def visit(self, with_dpd: typing.Callable[[], T_Result], without_dpd: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionCaptureRole.WITH_DPD:
            return with_dpd()
        if self is SessionCaptureRole.WITHOUT_DPD:
            return without_dpd()
