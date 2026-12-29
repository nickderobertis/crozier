

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdaptationCellStatus(enum.StrEnum):
    OK = "ok"
    FAILED = "failed"
    MISSING = "missing"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AdaptationCellStatus.OK:
            return ok()
        if self is AdaptationCellStatus.FAILED:
            return failed()
        if self is AdaptationCellStatus.MISSING:
            return missing()
