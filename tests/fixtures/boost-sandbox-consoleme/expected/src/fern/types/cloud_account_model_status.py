

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudAccountModelStatus(enum.StrEnum):
    ACTIVE = "active"
    IN_PROGRESS = "in-progress"
    IN_ACTIVE = "in-active"
    DELETED = "deleted"
    CREATED = "created"
    SUSPENDED = "suspended"
    DEPRECATED = "deprecated"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        in_active: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        created: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudAccountModelStatus.ACTIVE:
            return active()
        if self is CloudAccountModelStatus.IN_PROGRESS:
            return in_progress()
        if self is CloudAccountModelStatus.IN_ACTIVE:
            return in_active()
        if self is CloudAccountModelStatus.DELETED:
            return deleted()
        if self is CloudAccountModelStatus.CREATED:
            return created()
        if self is CloudAccountModelStatus.SUSPENDED:
            return suspended()
        if self is CloudAccountModelStatus.DEPRECATED:
            return deprecated()
