

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutoscalingProfile(enum.StrEnum):
    PROFILE_UNSPECIFIED = "PROFILE_UNSPECIFIED"
    OPTIMIZE_UTILIZATION = "OPTIMIZE_UTILIZATION"
    BALANCED = "BALANCED"
    UNRECOGNIZED = "UNRECOGNIZED"

    def visit(
        self,
        profile_unspecified: typing.Callable[[], T_Result],
        optimize_utilization: typing.Callable[[], T_Result],
        balanced: typing.Callable[[], T_Result],
        unrecognized: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AutoscalingProfile.PROFILE_UNSPECIFIED:
            return profile_unspecified()
        if self is AutoscalingProfile.OPTIMIZE_UTILIZATION:
            return optimize_utilization()
        if self is AutoscalingProfile.BALANCED:
            return balanced()
        if self is AutoscalingProfile.UNRECOGNIZED:
            return unrecognized()
