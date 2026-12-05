

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeConversationItemType(enum.StrEnum):
    """
    The type of the item (`message`, `function_call`, `function_call_output`).
    """

    MESSAGE = "message"
    FUNCTION_CALL = "function_call"
    FUNCTION_CALL_OUTPUT = "function_call_output"

    def visit(
        self,
        message: typing.Callable[[], T_Result],
        function_call: typing.Callable[[], T_Result],
        function_call_output: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeConversationItemType.MESSAGE:
            return message()
        if self is RealtimeConversationItemType.FUNCTION_CALL:
            return function_call()
        if self is RealtimeConversationItemType.FUNCTION_CALL_OUTPUT:
            return function_call_output()
