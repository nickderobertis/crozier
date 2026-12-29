

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMessagePartDeltaType(enum.StrEnum):
    MESSAGE_PART_DELTA = "message.part.delta"

    def visit(self, message_part_delta: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMessagePartDeltaType.MESSAGE_PART_DELTA:
            return message_part_delta()
