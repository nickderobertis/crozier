

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultEnvelopeMessageType(enum.StrEnum):
    RESULT = "RESULT"

    def visit(self, result: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResultEnvelopeMessageType.RESULT:
            return result()
