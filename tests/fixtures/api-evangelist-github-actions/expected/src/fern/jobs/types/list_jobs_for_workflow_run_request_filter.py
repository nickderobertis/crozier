

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListJobsForWorkflowRunRequestFilter(enum.StrEnum):
    LATEST = "latest"
    ALL = "all"

    def visit(self, latest: typing.Callable[[], T_Result], all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListJobsForWorkflowRunRequestFilter.LATEST:
            return latest()
        if self is ListJobsForWorkflowRunRequestFilter.ALL:
            return all_()
