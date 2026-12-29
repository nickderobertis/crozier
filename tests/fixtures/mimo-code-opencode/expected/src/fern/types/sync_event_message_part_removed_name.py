

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessagePartRemovedName(enum.StrEnum):
    MESSAGE_PART_REMOVED1 = "message.part.removed.1"

    def visit(self, message_part_removed1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessagePartRemovedName.MESSAGE_PART_REMOVED1:
            return message_part_removed1()
