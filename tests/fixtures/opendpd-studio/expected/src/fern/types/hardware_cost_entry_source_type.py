

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HardwareCostEntrySourceType(enum.StrEnum):
    CHECKPOINT_SHAPES = "checkpoint_shapes"
    STUDIO_FIXED_POINT_REPORT = "studio_fixed_point_report"
    USER_REPORT = "user_report"

    def visit(
        self,
        checkpoint_shapes: typing.Callable[[], T_Result],
        studio_fixed_point_report: typing.Callable[[], T_Result],
        user_report: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HardwareCostEntrySourceType.CHECKPOINT_SHAPES:
            return checkpoint_shapes()
        if self is HardwareCostEntrySourceType.STUDIO_FIXED_POINT_REPORT:
            return studio_fixed_point_report()
        if self is HardwareCostEntrySourceType.USER_REPORT:
            return user_report()
