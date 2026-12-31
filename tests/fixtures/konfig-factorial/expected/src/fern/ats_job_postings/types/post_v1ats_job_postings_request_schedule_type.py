

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1AtsJobPostingsRequestScheduleType(enum.StrEnum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"

    def visit(self, full_time: typing.Callable[[], T_Result], part_time: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostV1AtsJobPostingsRequestScheduleType.FULL_TIME:
            return full_time()
        if self is PostV1AtsJobPostingsRequestScheduleType.PART_TIME:
            return part_time()
