

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusEnvelopeMessageType(enum.StrEnum):
    STATUS = "STATUS"

    def visit(self, status: typing.Callable[[], T_Result]) -> T_Result:
        if self is StatusEnvelopeMessageType.STATUS:
            return status()
