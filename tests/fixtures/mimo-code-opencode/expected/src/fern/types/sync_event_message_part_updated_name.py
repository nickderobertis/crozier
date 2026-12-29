

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessagePartUpdatedName(enum.StrEnum):
    MESSAGE_PART_UPDATED1 = "message.part.updated.1"

    def visit(self, message_part_updated1: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessagePartUpdatedName.MESSAGE_PART_UPDATED1:
            return message_part_updated1()
