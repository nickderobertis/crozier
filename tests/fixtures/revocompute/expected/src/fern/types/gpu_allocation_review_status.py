

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GpuAllocationReviewStatus(enum.StrEnum):
    ACTIVE = "active"
    REVIEW = "review"

    def visit(self, active: typing.Callable[[], T_Result], review: typing.Callable[[], T_Result]) -> T_Result:
        if self is GpuAllocationReviewStatus.ACTIVE:
            return active()
        if self is GpuAllocationReviewStatus.REVIEW:
            return review()
