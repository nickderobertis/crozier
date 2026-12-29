

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMessagePartUpdatedType(enum.StrEnum):
    MESSAGE_PART_UPDATED = "message.part.updated"

    def visit(self, message_part_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMessagePartUpdatedType.MESSAGE_PART_UPDATED:
            return message_part_updated()
