

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduledJobUpdateJobType(enum.StrEnum):
    """
    The type of job to be performed
    """

    PROJECT_RESULTS = "project_results"

    def visit(self, project_results: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScheduledJobUpdateJobType.PROJECT_RESULTS:
            return project_results()
