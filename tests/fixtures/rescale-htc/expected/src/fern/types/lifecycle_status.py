

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LifecycleStatus(enum.StrEnum):
    DELETED = "DELETED"
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

    def visit(
        self,
        deleted: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LifecycleStatus.DELETED:
            return deleted()
        if self is LifecycleStatus.ACTIVE:
            return active()
        if self is LifecycleStatus.ARCHIVED:
            return archived()
