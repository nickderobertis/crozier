

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InterceptorHookPhase(enum.StrEnum):
    REQUEST = "request"
    RESPONSE = "response"

    def visit(self, request: typing.Callable[[], T_Result], response: typing.Callable[[], T_Result]) -> T_Result:
        if self is InterceptorHookPhase.REQUEST:
            return request()
        if self is InterceptorHookPhase.RESPONSE:
            return response()
