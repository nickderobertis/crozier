

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WatchEventKind(enum.StrEnum):
    ADD = "add"
    CHANGE = "change"
    UNLINK = "unlink"

    def visit(
        self,
        add: typing.Callable[[], T_Result],
        change: typing.Callable[[], T_Result],
        unlink: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WatchEventKind.ADD:
            return add()
        if self is WatchEventKind.CHANGE:
            return change()
        if self is WatchEventKind.UNLINK:
            return unlink()
