

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClarificationRequestType(enum.StrEnum):
    CLARIFICATION_REQUEST = "clarification_request"

    def visit(self, clarification_request: typing.Callable[[], T_Result]) -> T_Result:
        if self is ClarificationRequestType.CLARIFICATION_REQUEST:
            return clarification_request()
