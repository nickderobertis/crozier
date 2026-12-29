

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseObjectType(enum.StrEnum):
    RESPONSE = "response"

    def visit(self, response: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResponseObjectType.RESPONSE:
            return response()
