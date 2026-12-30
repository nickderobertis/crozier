

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoBarrier(enum.StrEnum):
    """
    clang-format on
    """

    BARRIER_NONE = "BARRIER_NONE"
    BARRIER_PRESENT = "BARRIER_PRESENT"
    BARRIER_LEGAL = "BARRIER_LEGAL"
    BARRIER_PHYSICAL = "BARRIER_PHYSICAL"

    def visit(
        self,
        barrier_none: typing.Callable[[], T_Result],
        barrier_present: typing.Callable[[], T_Result],
        barrier_legal: typing.Callable[[], T_Result],
        barrier_physical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoBarrier.BARRIER_NONE:
            return barrier_none()
        if self is GeostoreSegmentProtoBarrier.BARRIER_PRESENT:
            return barrier_present()
        if self is GeostoreSegmentProtoBarrier.BARRIER_LEGAL:
            return barrier_legal()
        if self is GeostoreSegmentProtoBarrier.BARRIER_PHYSICAL:
            return barrier_physical()
