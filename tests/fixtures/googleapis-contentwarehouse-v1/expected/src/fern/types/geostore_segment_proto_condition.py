

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoCondition(enum.StrEnum):
    CONDITION_GOOD = "CONDITION_GOOD"
    CONDITION_POOR = "CONDITION_POOR"

    def visit(
        self, condition_good: typing.Callable[[], T_Result], condition_poor: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreSegmentProtoCondition.CONDITION_GOOD:
            return condition_good()
        if self is GeostoreSegmentProtoCondition.CONDITION_POOR:
            return condition_poor()
