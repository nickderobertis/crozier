

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventCommandExecutedType(enum.StrEnum):
    COMMAND_EXECUTED = "command.executed"

    def visit(self, command_executed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventCommandExecutedType.COMMAND_EXECUTED:
            return command_executed()
