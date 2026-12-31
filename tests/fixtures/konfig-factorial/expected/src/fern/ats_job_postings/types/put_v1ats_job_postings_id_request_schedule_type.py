

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1AtsJobPostingsIdRequestScheduleType(enum.StrEnum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"

    def visit(self, full_time: typing.Callable[[], T_Result], part_time: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutV1AtsJobPostingsIdRequestScheduleType.FULL_TIME:
            return full_time()
        if self is PutV1AtsJobPostingsIdRequestScheduleType.PART_TIME:
            return part_time()
