

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseFunctionCallArgumentsDeltaType(enum.StrEnum):
    """
    The event type, must be `response.function_call_arguments.delta`.
    """

    RESPONSE_FUNCTION_CALL_ARGUMENTS_DELTA = "response.function_call_arguments.delta"

    def visit(self, response_function_call_arguments_delta: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseFunctionCallArgumentsDeltaType.RESPONSE_FUNCTION_CALL_ARGUMENTS_DELTA:
            return response_function_call_arguments_delta()
