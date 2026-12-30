

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Role(enum.StrEnum):
    """
    The role of the message sender
    """

    ASSISTANT = "assistant"
    USER = "user"
    SYSTEM = "system"
    FUNCTION = "function"
    TOOL = "tool"

    def visit(
        self,
        assistant: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        function: typing.Callable[[], T_Result],
        tool: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Role.ASSISTANT:
            return assistant()
        if self is Role.USER:
            return user()
        if self is Role.SYSTEM:
            return system()
        if self is Role.FUNCTION:
            return function()
        if self is Role.TOOL:
            return tool()
