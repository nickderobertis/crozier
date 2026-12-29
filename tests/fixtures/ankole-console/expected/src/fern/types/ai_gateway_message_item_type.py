

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayMessageItemType(enum.StrEnum):
    MESSAGE = "message"
    CHECKPOINT = "checkpoint"

    def visit(self, message: typing.Callable[[], T_Result], checkpoint: typing.Callable[[], T_Result]) -> T_Result:
        if self is AiGatewayMessageItemType.MESSAGE:
            return message()
        if self is AiGatewayMessageItemType.CHECKPOINT:
            return checkpoint()
