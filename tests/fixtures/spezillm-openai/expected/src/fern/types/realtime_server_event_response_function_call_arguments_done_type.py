

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseFunctionCallArgumentsDoneType(enum.StrEnum):
    """
    The event type, must be `response.function_call_arguments.done`.
    """

    RESPONSE_FUNCTION_CALL_ARGUMENTS_DONE = "response.function_call_arguments.done"

    def visit(self, response_function_call_arguments_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseFunctionCallArgumentsDoneType.RESPONSE_FUNCTION_CALL_ARGUMENTS_DONE:
            return response_function_call_arguments_done()
