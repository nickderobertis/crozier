

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoBicycleSafety(enum.StrEnum):
    BICYCLE_SAFETY_RECOMMENDED = "BICYCLE_SAFETY_RECOMMENDED"
    BICYCLE_SAFETY_NEUTRAL = "BICYCLE_SAFETY_NEUTRAL"
    BICYCLE_SAFETY_CAUTION = "BICYCLE_SAFETY_CAUTION"

    def visit(
        self,
        bicycle_safety_recommended: typing.Callable[[], T_Result],
        bicycle_safety_neutral: typing.Callable[[], T_Result],
        bicycle_safety_caution: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoBicycleSafety.BICYCLE_SAFETY_RECOMMENDED:
            return bicycle_safety_recommended()
        if self is GeostoreSegmentProtoBicycleSafety.BICYCLE_SAFETY_NEUTRAL:
            return bicycle_safety_neutral()
        if self is GeostoreSegmentProtoBicycleSafety.BICYCLE_SAFETY_CAUTION:
            return bicycle_safety_caution()
