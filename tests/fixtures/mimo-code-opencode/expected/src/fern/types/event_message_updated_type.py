

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMessageUpdatedType(enum.StrEnum):
    MESSAGE_UPDATED = "message.updated"

    def visit(self, message_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMessageUpdatedType.MESSAGE_UPDATED:
            return message_updated()
