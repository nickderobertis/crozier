

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConflictCode(enum.StrEnum):
    """
    Machine-distinguishable 409 reason on the apply / CV-mutation paths, so the client branches
    on a code rather than fragile prose. (The needs-sign-off 409 stays `ExportBlocked`, which
    already carries `blockedBulletIds`.)
    """

    STALE = "stale"
    ALREADY_APPLIED = "alreadyApplied"
    CV_LOCKED = "cvLocked"

    def visit(
        self,
        stale: typing.Callable[[], T_Result],
        already_applied: typing.Callable[[], T_Result],
        cv_locked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConflictCode.STALE:
            return stale()
        if self is ConflictCode.ALREADY_APPLIED:
            return already_applied()
        if self is ConflictCode.CV_LOCKED:
            return cv_locked()
