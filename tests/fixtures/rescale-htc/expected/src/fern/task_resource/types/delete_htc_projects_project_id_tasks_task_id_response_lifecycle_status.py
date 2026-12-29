

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteHtcProjectsProjectIdTasksTaskIdResponseLifecycleStatus(enum.StrEnum):
    DELETED = "DELETED"
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    def visit(
        self,
        deleted: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeleteHtcProjectsProjectIdTasksTaskIdResponseLifecycleStatus.DELETED:
            return deleted()
        if self is DeleteHtcProjectsProjectIdTasksTaskIdResponseLifecycleStatus.ACTIVE:
            return active()
        if self is DeleteHtcProjectsProjectIdTasksTaskIdResponseLifecycleStatus.ARCHIVED:
            return archived()
