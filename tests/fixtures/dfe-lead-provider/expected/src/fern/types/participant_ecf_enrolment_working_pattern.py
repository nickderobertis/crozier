

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentWorkingPattern(enum.StrEnum):
    """
    The current working pattern of an ECT. Reported as full or part-time by the school.
    """

    FULL_TIME = "full_time"
    PART_TIME = "part_time"

    def visit(self, full_time: typing.Callable[[], T_Result], part_time: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantEcfEnrolmentWorkingPattern.FULL_TIME:
            return full_time()
        if self is ParticipantEcfEnrolmentWorkingPattern.PART_TIME:
            return part_time()
