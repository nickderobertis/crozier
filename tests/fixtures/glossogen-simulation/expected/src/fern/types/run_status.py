

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStatus(enum.StrEnum):
    """
    Status of a simulation run.
    """

    SCENARIO_COMPLETE = "scenario_complete"
    IN_PROGRESS = "in_progress"
    STARTING = "starting"
    ERROR = "error"
    KILLED = "killed"

    def visit(
        self,
        scenario_complete: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        starting: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        killed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunStatus.SCENARIO_COMPLETE:
            return scenario_complete()
        if self is RunStatus.IN_PROGRESS:
            return in_progress()
        if self is RunStatus.STARTING:
            return starting()
        if self is RunStatus.ERROR:
            return error()
        if self is RunStatus.KILLED:
            return killed()
