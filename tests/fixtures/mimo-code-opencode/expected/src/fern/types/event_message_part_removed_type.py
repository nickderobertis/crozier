

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMessagePartRemovedType(enum.StrEnum):
    MESSAGE_PART_REMOVED = "message.part.removed"

    def visit(self, message_part_removed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMessagePartRemovedType.MESSAGE_PART_REMOVED:
            return message_part_removed()
