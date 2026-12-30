

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaptureReviewStatus(enum.StrEnum):
    INCLUDED = "included"
    EXCLUDED = "excluded"
    FAILED = "failed"

    def visit(
        self,
        included: typing.Callable[[], T_Result],
        excluded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CaptureReviewStatus.INCLUDED:
            return included()
        if self is CaptureReviewStatus.EXCLUDED:
            return excluded()
        if self is CaptureReviewStatus.FAILED:
            return failed()
