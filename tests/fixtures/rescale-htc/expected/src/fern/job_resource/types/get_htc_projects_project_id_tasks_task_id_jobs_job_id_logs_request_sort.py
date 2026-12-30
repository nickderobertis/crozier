

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort.ASC:
            return asc()
        if self is GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort.DESC:
            return desc()
