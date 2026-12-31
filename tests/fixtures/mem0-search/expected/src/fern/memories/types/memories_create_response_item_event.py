

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MemoriesCreateResponseItemEvent(enum.StrEnum):
    ADD = "ADD"
    UPDATE = "UPDATE"
    DELETE = "DELETE"

    def visit(
        self,
        add: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MemoriesCreateResponseItemEvent.ADD:
            return add()
        if self is MemoriesCreateResponseItemEvent.UPDATE:
            return update()
        if self is MemoriesCreateResponseItemEvent.DELETE:
            return delete()
