

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationClearedReason(enum.StrEnum):
    CLEARED_REASON_NONE = "CLEARED_REASON_NONE"
    CLEARED_REASON_TOC = "CLEARED_REASON_TOC"

    def visit(
        self, cleared_reason_none: typing.Callable[[], T_Result], cleared_reason_toc: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ScienceCitationClearedReason.CLEARED_REASON_NONE:
            return cleared_reason_none()
        if self is ScienceCitationClearedReason.CLEARED_REASON_TOC:
            return cleared_reason_toc()
