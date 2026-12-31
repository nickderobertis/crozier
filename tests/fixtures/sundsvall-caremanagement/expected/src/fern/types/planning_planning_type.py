

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanningPlanningType(enum.StrEnum):
    """
    The type of planning
    """

    WORK = "WORK"
    JOBSEEKING = "JOBSEEKING"
    SICK_LEAVE = "SICK_LEAVE"
    SFI = "SFI"
    OTHER = "OTHER"

    def visit(
        self,
        work: typing.Callable[[], T_Result],
        jobseeking: typing.Callable[[], T_Result],
        sick_leave: typing.Callable[[], T_Result],
        sfi: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanningPlanningType.WORK:
            return work()
        if self is PlanningPlanningType.JOBSEEKING:
            return jobseeking()
        if self is PlanningPlanningType.SICK_LEAVE:
            return sick_leave()
        if self is PlanningPlanningType.SFI:
            return sfi()
        if self is PlanningPlanningType.OTHER:
            return other()
