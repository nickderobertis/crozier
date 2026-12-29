

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayMessageItemStatus(enum.StrEnum):
    GENERATING = "generating"
    COMPLETE = "complete"
    ERROR = "error"
    RETRACTED = "retracted"

    def visit(
        self,
        generating: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        retracted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayMessageItemStatus.GENERATING:
            return generating()
        if self is AiGatewayMessageItemStatus.COMPLETE:
            return complete()
        if self is AiGatewayMessageItemStatus.ERROR:
            return error()
        if self is AiGatewayMessageItemStatus.RETRACTED:
            return retracted()
