

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MemoriesHistoryListResponseItemEvent(enum.StrEnum):
    """
    The type of event that occurred
    """

    ADD = "ADD"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    def visit(
        self,
        add: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MemoriesHistoryListResponseItemEvent.ADD:
            return add()
        if self is MemoriesHistoryListResponseItemEvent.UPDATE:
            return update()
        if self is MemoriesHistoryListResponseItemEvent.DELETE:
            return delete()
