

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessageUpdatedName(enum.StrEnum):
    MESSAGE_UPDATED1 = "message.updated.1"

    def visit(self, message_updated1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessageUpdatedName.MESSAGE_UPDATED1:
            return message_updated1()
