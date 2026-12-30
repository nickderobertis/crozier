

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeHistoryChangeChangeType(enum.StrEnum):
    """
    Action performed on the entity.
    """

    ARCHIVE = "archive"
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    PUBLISH = "publish"

    def visit(
        self,
        archive: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        publish: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeHistoryChangeChangeType.ARCHIVE:
            return archive()
        if self is ChangeHistoryChangeChangeType.CREATE:
            return create()
        if self is ChangeHistoryChangeChangeType.UPDATE:
            return update()
        if self is ChangeHistoryChangeChangeType.DELETE:
            return delete()
        if self is ChangeHistoryChangeChangeType.PUBLISH:
            return publish()
